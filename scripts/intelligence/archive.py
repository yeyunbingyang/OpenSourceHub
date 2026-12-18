"""仅使用实际采集批次，生成不可变报告与可重复构建的 HTML 数据包。"""
from __future__ import annotations
import argparse
import json
import re
from calendar import monthrange
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlsplit
from .scoring import identity, rank_recommendations

ROOT=Path(__file__).resolve().parents[2]
TZ=timezone(timedelta(hours=8))
PERIODS={"daily":"日报","weekly":"周报","monthly":"月报"}
SAFE_ID=re.compile(r"[a-zA-Z0-9_-]{1,160}")
SLUG=re.compile(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+")
LIMITS={"daily":30,"weekly":12,"monthly":12}

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def write(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

def immutable(path,obj):
    if path.exists():
        if read(path)!=obj:
            raise ValueError("immutable collision: "+path.name)
    else:
        write(path,obj)

def local_day(value):
    dt=datetime.fromisoformat(value)
    if dt.tzinfo is None:
        raise ValueError("timestamp without timezone")
    return dt.astimezone(TZ).date()

def bounds(period,d):
    if period=="daily":
        return d,d
    if period=="weekly":
        a=d-timedelta(days=d.weekday())
        return a,a+timedelta(days=6)
    a=d.replace(day=1)
    return a,a.replace(day=monthrange(a.year,a.month)[1])

def slug_from_url(url):
    u=urlsplit(url)
    return u.path.strip("/").removesuffix(".git").casefold() if u.hostname=="github.com" else ""

def validate_run(run):
    if run.get("schema_version")!=1 or not SAFE_ID.fullmatch(run["run_id"]):
        raise ValueError("invalid batch")
    local_day(run["collected_at"])
    ids=set()
    for s in run["snapshots"]:
        if not SAFE_ID.fullmatch(s["source_id"]) or s["source_id"] in ids or s["status"] not in ("success","partial","error"):
            raise ValueError("invalid source status")
        ids.add(s["source_id"])
        if s["item_count"]!=len(s["items"]):
            raise ValueError("invalid item count")
        for row in s["items"]:
            if "repository" in row:
                if not SLUG.fullmatch(row["repository"]) or slug_from_url(row["url"])!=row["repository"].casefold():
                    raise ValueError("invalid repository")
                for k in ("stars","forks","stars_delta"):
                    if row.get(k) is not None and (type(row[k]) is not int or row[k]<0):
                        raise ValueError("invalid metric")
            else:
                u=urlsplit(row["url"])
                if u.scheme not in ("http","https") or not u.hostname or u.username or u.password:
                    raise ValueError("invalid media url")
                local_day(row["published_at"])
    counts={k:sum(s["status"]==k for s in run["snapshots"]) for k in ("success","partial","error")}
    n=len(ids)
    if not n or any(run["summary"][k]!=v for k,v in counts.items()) or run["summary"]["attempted_sources"]!=n:
        raise ValueError("invalid audit counts")
    if run["summary"]["success_rate"]!=round(100*counts["success"]/n,2) or run["summary"]["usable_rate"]!=round(100*(counts["success"]+counts["partial"])/n,2):
        raise ValueError("invalid audit rate")

def daily_runs(runs):
    result={}
    for r in sorted(runs,key=lambda r:(r["collected_at"],r["run_id"])):
        result[local_day(r["collected_at"])]=r
    return result

def compact_status(s):
    return {k:s.get(k) for k in ("source_id","source_url","resolved_source_url","status","item_count","expected_count","invalid_count","error","collected_at")}

def select_snapshots(runs,cutoff):
    """保留最近完整成功快照；最近失败在独立 attempt 字段明确显示。"""
    result={}
    for r in sorted(runs,key=lambda r:(r["collected_at"],r["run_id"])):
        if r["collected_at"]>cutoff:
            continue
        for s in r["snapshots"]:
            obj=result.setdefault(s["source_id"],{"latest_attempt":None,"snapshot":None})
            obj["latest_attempt"]=compact_status(s)
            if s["status"]=="success" or (s["status"]=="partial" and (obj["snapshot"] is None or obj["snapshot"]["status"]=="partial")):
                obj["snapshot"]=s
    return result

def project_rows(snapshots,period,limit):
    src="trending-"+period
    s=next((s for s in snapshots if s["source_id"]==src and s["status"] in ("success","partial")),None)
    return s["items"] if s else []

def mdtext(v):
    # 外部标题及描述作为普通文字，不插入外部 Markdown/HTML 指令。
    return str(v if v is not None else "未知").replace("\r"," ").replace("\n"," ").replace("<","＜").replace(">","＞").replace("[","［").replace("]","］").replace("|","｜")

def markdown_report(r):
    lines=["# "+r["title"],"",f"覆盖日期：{r['coverage_start']} 至 {r['coverage_end']}（UTC+8）",
           f"实际采集日：{r['observed_days']}/{r['expected_days']}；{r['state_label']}",
           f"完整成功来源尝试：{r['success']}/{r['attempted']}；统计口径为每采集日最后一批。",
           "", "## GitHub 项目观察","",
           "以下为覆盖区间内最近可用的上游滚动周期榜单，不是自然周期内累计 Stars 增量。",""]
    for p in r["projects"]:
        lines.append(f"- {mdtext(p['repository'])} — 排名 {p.get('rank','未知')}，Stars {mdtext(p.get('stars'))}，周期增量 {mdtext(p.get('stars_delta'))}；{mdtext(p.get('description'))}。来源：{p['url']}")
        analysis=p.get("analysis") or {}
        if isinstance(analysis,dict):
            for field,label in (("overview","项目定位"),("problem","解决的问题"),("core_features","核心功能"),("technology","主要技术"),("use_cases","使用场景"),("getting_started","快速开始"),("maintenance","维护状态"),("audience","适用人群")):
                value=analysis.get(field)
                if isinstance(value,list):
                    value="；".join(str(x) for x in value)
                if value:
                    lines.append(f"  - {label}：{mdtext(value)}")
            refs=analysis.get("evidence") or []
            if isinstance(refs,list):
                for ref in refs[:8]:
                    if isinstance(ref,dict) and ref.get("url"):
                        lines.append(f"  - 依据：{mdtext(ref.get('title') or '官方资料')} {mdtext(ref['url'])}")
    if not r["projects"]:
        lines.append("暂无可用榜单。")
    lines+=["","## 媒体与社区资讯",""]
    for a in r["media"]:
        lines.append(f"- {mdtext(a['title'])}（{a['published_at']}，{a['source_id']}） {a['url']}")
    if not r["media"]:
        lines.append("该覆盖日期内暂无已取得且发布时间匹配的资讯。")
    lines+=["","## 采集质量与限制","", "不补造缺失增长量，不把滚动周期榜增量相加，不将候选项目自动收录。媒体仅保留原始标题和链接。"]
    for s in r["sources"]:
        lines.append(f"- {s['source_id']}：{s['status']} / {s['item_count']} 条；{s['collected_at']}；{s['error'] or '无错误'}")
    return "\n".join(lines)+"\n"

def make_report(period,start,end,asof,runs,revision,finalized):
    daymap=daily_runs(runs)
    selected=[r for d,r in sorted(daymap.items()) if start<=d<=end]
    if not selected:
        return None
    snapshots=[s for r in selected for s in r["snapshots"]]
    latest=select_snapshots(selected,asof)
    usable=[v["snapshot"] for v in latest.values() if v["snapshot"]]
    media={}
    for r in selected:
        for a in r["media"]:
            if start<=local_day(a["published_at"])<=end and a["published_at"]<=asof:
                media.setdefault(a["article_id"],a)
    expected=(end-start).days+1
    observed=len(selected)
    success=sum(s["status"]=="success" for s in snapshots)
    attempted=len(snapshots)
    label="正式周期汇总" if finalized else "周期进行中"
    if observed<expected or success<attempted:
        label+=" · 覆盖不完整"
    key=period+"-"+start.isoformat()
    rid=key+"-"+revision
    return {"report_id":rid,"period_key":key,"period":period,"title":"开源"+PERIODS[period]+" · "+start.isoformat()+((" 至 "+end.isoformat()) if start!=end else ""),
        "coverage_start":start.isoformat(),"coverage_end":end.isoformat(),"data_cutoff_at":asof,"observed_days":observed,"expected_days":expected,
        "finalized":finalized,"state_label":label,"success":success,"attempted":attempted,"run_ids":[r["run_id"] for r in selected],
        "projects":project_rows(usable,period,20 if period=="monthly" else 10),
        "media":sorted(media.values(),key=lambda a:a["published_at"],reverse=True)[:50],
        "sources":[v["latest_attempt"] for v in latest.values()],
        "board_collected_at":next((s["collected_at"] for s in usable if s["source_id"]=="trending-"+period),None)}

def report_index(root):
    records=[]
    for path in sorted((root/"reports").glob("*/*.json")):
        r=read(path)
        rid=r["report_id"]
        if not SAFE_ID.fullmatch(rid) or path.stem!=rid or path.parent.name!=r["period"] or r["period"] not in PERIODS or not path.with_suffix(".md").is_file():
            raise ValueError("invalid report archive")
        records.append({k:r[k] for k in ("report_id","period_key","period","title","coverage_start","coverage_end","data_cutoff_at","observed_days","expected_days","finalized","state_label")} | {"path":path.relative_to(root).as_posix(),"markdown_path":path.with_suffix(".md").relative_to(root).as_posix()})
    return sorted(records,key=lambda r:(r["coverage_end"],r["data_cutoff_at"],r["report_id"]),reverse=True)

def ingest(root,batch):
    validate_run(batch)
    immutable(root/"intelligence/runs"/(batch["run_id"]+".json"),batch)
    runs=[read(p) for p in sorted((root/"intelligence/runs").glob("*.json"))]
    for r in runs:
        validate_run(r)
    cutoff=max(r["collected_at"] for r in runs)
    today=local_day(cutoff)
    # 当前日/周/月观察，以及已结束且存在采集数据的周期。旧修订不覆盖。
    existing=report_index(root)
    final_keys={r["period_key"] for r in existing if r["finalized"]}
    dates=set(daily_runs(runs))
    revision=batch["run_id"]
    for period in PERIODS:
        periods={bounds(period,d) for d in dates}
        for start,end in sorted(periods):
            finalized=end<today
            key=period+"-"+start.isoformat()
            if finalized and key in final_keys:
                continue
            if not finalized and not start<=today<=end:
                continue
            r=make_report(period,start,end,cutoff,runs,revision,finalized)
            if not r:
                continue
            path=root/"reports"/period/(r["report_id"]+".json")
            immutable(path,r)
            md=path.with_suffix(".md")
            body=markdown_report(r)
            if md.exists() and md.read_text(encoding="utf-8")!=body:
                raise ValueError("immutable Markdown collision")
            if not md.exists():
                md.write_text(body,encoding="utf-8")
    index=report_index(root)
    write(root/"reports/index.json",{"schema_version":1,"reports":index})
    latest_run=max(runs,key=lambda r:(r["collected_at"],r["run_id"]))
    latest=select_snapshots(runs,cutoff)
    # 全部快照参与评分，评分器仅选有效窗口；保留最新成功值与最新尝试的区别。
    ranking=rank_recommendations([s for r in runs for s in r["snapshots"] if s.get("period") or s["source_id"]=="stars-top100"],cutoff)
    write(root/"intelligence/latest.json",{"schema_version":1,"collected_at":cutoff,"run_id":latest_run["run_id"],"summary":latest_run["summary"],"sources":latest,"recommendations":ranking})
    print("REPORT_ARCHIVE "+json.dumps({"reports":len(index),"daily":sum(r["period"]=="daily" for r in index),"weekly":sum(r["period"]=="weekly" for r in index),"monthly":sum(r["period"]=="monthly" for r in index),"run_id":batch["run_id"]},ensure_ascii=False))

def bundle(root,registry,inbox):
    source_config=read(root/"intelligence/sources.json")
    latest_path=root/"intelligence/latest.json"
    latest=read(latest_path) if latest_path.exists() else None
    research_path=root/"intelligence/research.json"
    research=read(research_path) if research_path.exists() else {"projects":{}}
    research_map=research.get("projects",{})
    def attach_research(rows):
        for row in rows:
            repo=row.get("repository")
            analysis=research_map.get(repo)
            if not analysis:
                continue
            row["analysis"]=analysis
            row["analysis_status"]="generated_from_official_readme"
            row["analysis_generated_at"]=research.get("generated_at")
            row["analysis_source_url"]="https://github.com/"+repo
            row["analysis_evidence"]=[{"title":"Official GitHub repository README","url":"https://github.com/"+repo}]
    if latest:
        for source in latest.get("sources",{}).values():
            snapshot=source.get("snapshot") or {}
            attach_research(snapshot.get("items",[]))
    index=report_index(root)
    idx=root/"reports/index.json"
    if idx.exists() and read(idx)!={"schema_version":1,"reports":index}:
        raise ValueError("stale report index")
    # 仅嵌入每周期最新修订的有限数量；历史索引与文件全部保留。
    selected={};count={p:0 for p in PERIODS};details={}
    for entry in index:
        p=entry["period"]
        key=entry["period_key"]
        if key in selected or count[p]>=LIMITS[p]:
            continue
        selected[key]=entry["report_id"];count[p]+=1
        detail=read(root/entry["path"])
        attach_research(detail.get("projects",[]))
        details[entry["report_id"]]=detail|{"markdown":(root/entry["markdown_path"]).read_text(encoding="utf-8")}
    resource_map={slug_from_url(p["repository"]):p["id"] for p in registry["resources"] if slug_from_url(p["repository"])}
    inbox_map={slug_from_url(p["repository"]):{"id":p["id"],"status":p["status"]} for p in inbox["candidates"] if slug_from_url(p["repository"])}
    return {"schema_version":1,"source_config":source_config["sources"],"latest":latest,"reports":index,"details":details,"resource_map":resource_map,"inbox_map":inbox_map}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--input",required=True,type=Path)
    ap.add_argument("--root",type=Path,default=ROOT)
    args=ap.parse_args()
    inputs=sorted(args.input.glob("probe-*.json")) if args.input.is_dir() else [args.input]
    if not inputs:
        raise ValueError("no live batch")
    for path in inputs:
        ingest(args.root,read(path))

if __name__=="__main__":
    main()
