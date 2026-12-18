"""独立只读采集与证据，不写资源库或 HTML。"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import re
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timedelta,timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import urlsplit,urlunsplit,urljoin
from xml.etree import ElementTree as ET
import httpx
from .trending import parse_trending_html,period_key
from .scoring import rank_recommendations,identity

ROOT=Path(__file__).resolve().parents[2]
TZ=timezone(timedelta(hours=8))
HOSTS={"github.com","api.github.com","github.blog","blog.github.com","www.cncf.io","cncf.io","lobste.rs","hacker-news.firebaseio.com"}
SLUG=re.compile(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+")
MAX_BYTES=4*1024*1024

def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def timestamp(value):
    if value is None:
        return None
    try:
        if type(value) is int:
            dt=datetime.fromtimestamp(value,timezone.utc)
        else:
            try:
                dt=datetime.fromisoformat(value.replace("Z","+00:00"))
            except ValueError:
                dt=parsedate_to_datetime(value)
        return dt.astimezone(timezone.utc).isoformat(timespec="seconds") if dt and dt.tzinfo else None
    except (ValueError,TypeError,AttributeError,OverflowError,OSError):
        return None

def number(v):
    return v if type(v) is int and v>=0 else None

def safe_url(value):
    try:
        u=urlsplit(value.strip())
        if u.scheme not in ("http","https") or not u.hostname or u.username or u.password:
            return None
        return urlunsplit((u.scheme.lower(),u.netloc.lower(),u.path or "/",u.query,""))
    except (ValueError,AttributeError):
        return None

class FetchError(RuntimeError):
    pass

class Fetcher:
    def __init__(self):
        self.client=httpx.Client(timeout=httpx.Timeout(15,connect=8),follow_redirects=False,headers={"User-Agent":"OpenSourceHub-intelligence/0.1 (public source audit)"})
    def close(self):
        self.client.close()
    def get(self,url,params=None):
        # 仅跟随媒体白名单内的 HTTPS 同站重定向；API 不跟随重定向。
        original=urlsplit(url)
        feed_hosts={"github.blog","www.cncf.io","cncf.io","lobste.rs"}
        redirect_hosts={original.hostname}
        if original.hostname in {"github.blog","blog.github.com"}:
            redirect_hosts={"github.blog","blog.github.com"}
        if original.hostname in {"www.cncf.io","cncf.io"}:
            redirect_hosts={"www.cncf.io","cncf.io"}
        current=url;requests=0;redirects=0;attempt=1
        while attempt<=3:
            u=urlsplit(current)
            if u.scheme!="https" or u.hostname not in HOSTS or u.username or u.password or u.port not in (None,443):
                raise FetchError("unsafe_source")
            headers={}
            if u.hostname=="api.github.com":
                headers={"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"}
                if os.getenv("GH_TOKEN"):
                    headers["Authorization"]="Bearer "+os.environ["GH_TOKEN"]
            try:
                requests+=1
                with self.client.stream("GET",current,params=params,headers=headers) as r:
                    if r.status_code in (301,302,303,307,308):
                        if original.hostname not in feed_hosts or redirects>=3 or not r.headers.get("Location"):
                            raise FetchError("redirect_rejected")
                        target=urljoin(str(r.url),r.headers["Location"])
                        t=urlsplit(target)
                        if t.scheme!="https" or t.hostname not in redirect_hosts or t.username or t.password or t.port not in (None,443):
                            raise FetchError("redirect_rejected_"+re.sub(r"[^a-z0-9]","_",t.hostname or "unknown")[:80])
                        current=target;params=None;redirects+=1
                        continue
                    if r.status_code in (429,502,503,504):
                        wait=r.headers.get("Retry-After","")
                        delay=int(wait) if wait.isdigit() else attempt*2
                        if attempt<3 and delay<=10:
                            time.sleep(delay);attempt+=1;continue
                    if r.status_code!=200:
                        raise FetchError("http_"+str(r.status_code))
                    data=bytearray()
                    for chunk in r.iter_bytes():
                        data.extend(chunk)
                        if len(data)>MAX_BYTES:
                            raise FetchError("response_too_large")
                    return bytes(data),requests
            except (httpx.TimeoutException,httpx.NetworkError):
                if attempt==3:
                    raise FetchError("network_or_timeout")
                time.sleep(attempt);attempt+=1
        raise FetchError("retry_exhausted")

def repo_from_api(row):
    slug=row.get("full_name")
    if not isinstance(slug,str) or not SLUG.fullmatch(slug) or row.get("private") is not False or type(row.get("id")) is not int or row["id"]<=0:
        raise ValueError("invalid public repository")
    owner=row.get("owner") or {}
    return {"github_id":row["id"],"repository":slug,"name":row.get("name"),"owner":owner.get("login"),"url":"https://github.com/"+slug,"description":row.get("description"),"homepage":safe_url(row.get("homepage") or "") if row.get("homepage") else None,"language":row.get("language"),"stars":number(row.get("stargazers_count")),"forks":number(row.get("forks_count")),"watchers":number(row.get("watchers_count")),"open_issues":number(row.get("open_issues_count")),"topics":row.get("topics") or [],"license":(row.get("license") or {}).get("spdx_id"),"created_at":timestamp(row.get("created_at")),"updated_at":timestamp(row.get("updated_at")),"pushed_at":timestamp(row.get("pushed_at")),"archived":row.get("archived"),"disabled":row.get("disabled"),"default_branch":row.get("default_branch"),"stars_delta":None}

def media_row(s,title,url,when,external_id=None):
    title=" ".join((title or "").split())[:500]
    link=safe_url(url);date=timestamp(when)
    if not title or not link or not date:
        return None
    return {"article_id":hashlib.sha256(link.encode()).hexdigest()[:24],"source_id":s["id"],"source_article_id":str(external_id)[:200] if external_id else None,"title":title,"url":link,"published_at":date,"summary":None,"summary_state":"untranslated"}

def feed_rows(s,body):
    if b"<!DOCTYPE" in body.upper() or b"<!ENTITY" in body.upper() or b"\x00" in body:
        raise ValueError("xml_dtd_or_encoding_rejected")
    root=ET.fromstring(body)
    def local(tag):
        return tag.rsplit("}",1)[-1]
    entries=[n for n in root.iter() if local(n.tag) in ("item","entry")]
    if not entries:
        raise ValueError("no_feed_entries")
    rows=[];invalid=0
    for entry in entries[:s["limit"]]:
        fields={}
        for child in entry:
            k=local(child.tag)
            if k=="link":
                if child.get("rel","alternate")=="alternate":
                    fields["link"]=child.get("href") or child.text
            elif k in ("title","pubDate","published","date","guid","id"):
                fields[k]="".join(child.itertext())
        row=media_row(s,fields.get("title"),fields.get("link"),fields.get("pubDate") or fields.get("published") or fields.get("date"),fields.get("guid") or fields.get("id"))
        if row:
            rows.append(row)
        else:
            invalid+=1
    return rows,invalid,len(entries)

def error_code(exc):
    if isinstance(exc,FetchError) and re.fullmatch(r"[a-z0-9_]+",str(exc)):
        return str(exc)
    return type(exc).__name__

def collect_source(s,fetch,stamp,run_id):
    r={"snapshot_id":run_id+"-"+s["id"],"source_id":s["id"],"source_url":s["url"],"period":s.get("period"),"collected_at":stamp,"status":"error","items":[],"expected_count":None,"invalid_count":0,"request_count":0,"error":None}
    def request(url,params=None):
        r["request_count"]+=1
        body,attempts=fetch(url,params);r["request_count"]+=attempts-1
        return body
    try:
        kind=s["kind"]
        if kind=="trending":
            p=parse_trending_html(request(s["url"]).decode("utf-8","replace"),s["period"])
            r.update(items=[{"github_id":None,"repository":x.full_name,"url":x.html_url,"description":x.description,"language":x.language,"stars":x.stars_count,"forks":x.forks_count,"stars_delta":x.stars_delta,"topics":list(x.topics),"rank":x.rank} for x in p.items],expected_count=p.card_count,invalid_count=p.skipped_count+sum(x.stars_count is None for x in p.items),duplicate_count=p.duplicate_count,period_key=period_key(s["period"],datetime.fromisoformat(stamp)))
        elif kind in ("stars","new"):
            limit=s.get("limit")
            if type(limit) is not int or limit<1 or limit>100:
                raise ValueError("invalid_search_limit")
            # Latest means newest by repository creation time, not repositories
            # created within an arbitrary rolling seven-day window.
            query="stars:>=100 fork:false is:public" if kind=="stars" else "is:public"
            sort=s.get("sort","stars" if kind=="stars" else "created")
            order=s.get("order","desc")
            if sort not in ("stars","created","updated") or order not in ("asc","desc"):
                raise ValueError("invalid_search_sort")
            params={"q":query,"sort":sort,"order":order,"per_page":limit,"page":1}
            data=json.loads(request(s["url"],params))
            r.update(query=params,total_count=number(data.get("total_count")),incomplete_results=data.get("incomplete_results"))
            if r["total_count"] is None or type(r["incomplete_results"]) is not bool or not isinstance(data.get("items"),list):
                raise ValueError("invalid_search_response")
            r["expected_count"]=min(limit,r["total_count"])
            for rank,row in enumerate(data["items"][:limit],1):
                try:
                    item=repo_from_api(row)
                    if item["stars"] is None:
                        raise ValueError("missing Stars")
                    item["rank"]=rank;r["items"].append(item)
                except (ValueError,TypeError,KeyError,AttributeError):
                    r["invalid_count"]+=1
            r["invalid_count"]+=max(0,r["expected_count"]-len(data["items"]))
            if len(r["items"])<r["expected_count"]:
                r["invalid_count"]+=r["expected_count"]-len(r["items"])
        elif kind=="feed":
            failures=[]
            for endpoint in [s["url"],*s.get("alternate_urls",[])]:
                try:
                    rows,invalid,total=feed_rows(s,request(endpoint))
                    if not rows:
                        raise ValueError("no_valid_feed_rows")
                    r.update(items=rows,invalid_count=invalid,expected_count=min(total,s["limit"]),resolved_source_url=endpoint)
                    break
                except (FetchError,ValueError,ET.ParseError) as exc:
                    failures.append({"url":endpoint,"error":error_code(exc)})
            r["endpoint_failures"]=failures
            if not r["items"]:
                raise FetchError(failures[-1]["error"] if failures else "no_valid_records")
        elif kind=="hn":
            ids=json.loads(request(s["url"]))
            if not isinstance(ids,list):
                raise ValueError("invalid_hn_list")
            ids=list(dict.fromkeys(i for i in ids if type(i) is int and i>0))[:s["limit"]]
            r["expected_count"]=len(ids)
            for i in ids:
                try:
                    item=json.loads(request("https://hacker-news.firebaseio.com/v0/item/"+str(i)+".json"))
                    if not isinstance(item,dict) or item.get("type")!="story" or item.get("dead") or item.get("deleted"):
                        raise ValueError("invalid_hn_item")
                    row=media_row(s,item.get("title"),item.get("url") or "https://news.ycombinator.com/item?id="+str(i),item.get("time"),i)
                    if not row:
                        raise ValueError("invalid_hn_fields")
                    row["discussion_url"]="https://news.ycombinator.com/item?id="+str(i);r["items"].append(row)
                except (ValueError,TypeError,FetchError,KeyError):
                    r["invalid_count"]+=1
        else:
            raise ValueError("unsupported_source")
        unique={}
        for row in r["items"]:
            k=identity(row) if "repository" in row else row["article_id"]
            unique.setdefault(k,row)
        dup=len(r["items"])-len(unique)
        r["duplicate_count"]=r.get("duplicate_count",0)+dup
        r["items"]=list(unique.values())
        complete=r["invalid_count"]==0 and not r.get("incomplete_results",False) and r["duplicate_count"]==0
        if r["items"]:
            r["status"]="success" if complete else "partial"
        else:
            r["error"]="no_valid_records"
    except (FetchError,ValueError,TypeError,KeyError,AttributeError,RuntimeError,ET.ParseError) as exc:
        r["error"]=error_code(exc);r["status"]="partial" if r["items"] else "error"
    r["item_count"]=len(r["items"]);r["finished_at"]=now()
    return r

def enrich(snapshots,fetch):
    known={};pending={}
    for s in snapshots:
        for row in s["items"]:
            if "repository" not in row:
                continue
            slug=row["repository"].casefold()
            if row.get("github_id") is not None:
                known[slug]=row
            else:
                pending[slug]=row["repository"]
    targets={k:v for k,v in pending.items() if k not in known}
    def lookup(pair):
        k,slug=pair
        try:
            raw,_=fetch("https://api.github.com/repos/"+slug,None)
            return k,repo_from_api(json.loads(raw))
        except (FetchError,ValueError,KeyError,TypeError,AttributeError):
            return k,None
    with ThreadPoolExecutor(max_workers=4) as pool:
        results=dict(pool.map(lookup,targets.items()))
    known.update({k:v for k,v in results.items() if v})
    repositories={}
    for s in snapshots:
        for row in s["items"]:
            if "repository" not in row:
                continue
            m=known.get(row["repository"].casefold())
            if m and row.get("github_id") is None:
                for field in ("github_id","name","owner","homepage","watchers","open_issues","license","created_at","updated_at","pushed_at","archived","disabled","default_branch"):
                    row[field]=m.get(field)
                if not row.get("topics"):
                    row["topics"]=m.get("topics",[])
            k=identity(row)
            if k not in repositories:
                original=m or row
                repositories[k]={**{field:original.get(field) for field in ("github_id","repository","name","owner","url","description","homepage","language","stars","forks","watchers","open_issues","topics","license","created_at","updated_at","pushed_at","archived","disabled","default_branch")},"repository_key":k,"sources":[]}
            if s["source_id"] not in repositories[k]["sources"]:
                repositories[k]["sources"].append(s["source_id"])
    return list(repositories.values()),{"requested":len(targets),"resolved":sum(v is not None for v in results.values()),"unresolved":sum(v is None for v in results.values())}

def collect(config,output,strict=False):
    stamp=now()
    run_id="probe-"+datetime.fromisoformat(stamp).strftime("%Y%m%dT%H%M%SZ")+"-"+os.getenv("GITHUB_RUN_ID","local")+"-"+os.getenv("GITHUB_RUN_ATTEMPT","1")
    output.mkdir(parents=True,exist_ok=True)
    target=output/(run_id+".json")
    if target.exists():
        raise FileExistsError(target)
    enabled=[s for s in config["sources"] if s["enabled"]]
    client=Fetcher()
    try:
        with ThreadPoolExecutor(max_workers=4) as pool:
            snapshots=list(pool.map(lambda s:collect_source(s,client.get,stamp,run_id),enabled))
        repositories,metadata=enrich(snapshots,client.get)
    finally:
        client.close()
    counts=Counter(s["status"] for s in snapshots);total=len(enabled)
    required={s["id"] for s in enabled if s.get("required")}
    required_ok=bool(required) and all(s["status"]=="success" for s in snapshots if s["source_id"] in required)
    summary={"attempted_sources":total,"success":counts["success"],"partial":counts["partial"],"error":counts["error"],"success_rate":round(100*counts["success"]/total,2) if total else None,"usable_rate":round(100*(counts["success"]+counts["partial"])/total,2) if total else None,"required_sources_ok":required_ok,"metadata":metadata,"unique_repositories":len(repositories)}
    media={}
    for s in snapshots:
        for item in s["items"]:
            if "article_id" in item:
                row=media.setdefault(item["article_id"],{**item,"sources":[]})
                if item["source_id"] not in row["sources"]:
                    row["sources"].append(item["source_id"])
    payload={"schema_version":1,"run_id":run_id,"collected_at":stamp,"finished_at":now(),"summary":summary,"snapshots":snapshots,"repositories":repositories,"media":list(media.values()),"recommendations":rank_recommendations([s for s in snapshots if s.get("period") or s["source_id"]=="stars-top100"],stamp)}
    with target.open("x",encoding="utf-8") as f:
        json.dump(payload,f,ensure_ascii=False,indent=2);f.write("\n")
    lines=["| Source | Status | Valid | Expected | Invalid | Error |","|---|---|---:|---:|---:|---|"]
    for s in snapshots:
        print("SOURCE",s["source_id"],s["status"],"items="+str(s["item_count"]),"expected="+str(s["expected_count"]),"invalid="+str(s["invalid_count"]),"error="+str(s["error"]),flush=True)
        lines.append("| "+" | ".join(str(s.get(k)) for k in ("source_id","status","item_count","expected_count","invalid_count","error"))+" |")
    print("LIVE_SUMMARY "+json.dumps(summary,ensure_ascii=False,sort_keys=True),flush=True)
    md="# Live public source probe\n\n"+"\n".join(lines)+"\n\nSuccess: "+str(summary["success"])+"/"+str(total)+" ("+str(summary["success_rate"])+"%); usable: "+str(summary["usable_rate"])+"%.\n"
    (output/"summary.md").write_text(md,encoding="utf-8")
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"],"a",encoding="utf-8") as f:
            f.write(md)
    return 1 if strict and not required_ok else 0

def main():
    ap=argparse.ArgumentParser(description="只读公开情报真实采集探测")
    ap.add_argument("--output",required=True,type=Path)
    ap.add_argument("--strict",action="store_true",help="核心三榜及 Stars 榜必须完整成功")
    args=ap.parse_args()
    config=json.loads((ROOT/"intelligence/sources.json").read_text(encoding="utf-8"))
    raise SystemExit(collect(config,args.output,args.strict))

if __name__=="__main__":
    main()
