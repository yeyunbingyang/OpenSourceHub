"""Public GitHub metadata -> review inbox; explicit approval -> registered resource."""
import argparse
import csv
import hashlib
import json
import os
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.parse import urlsplit
import build

ROOT=build.ROOT
def read(name):
    return json.loads((ROOT/name).read_text(encoding="utf-8"))
def write(name,data):
    target=ROOT/name
    temp=target.with_suffix(target.suffix+".tmp")
    temp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    temp.replace(target)
def now():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")
def slug(text):
    s=text.strip()
    if "://" in s:
        u=urlsplit(s)
        if u.scheme!="https" or u.netloc.lower()!="github.com":
            raise ValueError("Only public GitHub repository URLs supported")
        s=u.path.strip("/")
    s=s.removesuffix(".git")
    if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+",s) or s.split("/")[1] in {".",".."}:
        raise ValueError("Expected owner/repo or https://github.com/owner/repo")
    return s.lower()
def api(path):
    headers={"Accept":"application/vnd.github+json","User-Agent":"OpenSourceHub-intake"}
    if os.getenv("GH_TOKEN"):
        headers["Authorization"]="Bearer "+os.environ["GH_TOKEN"]
    with urlopen(Request("https://api.github.com/"+path,headers=headers),timeout=20) as f:
        return json.load(f)
def stars(user,limit):
    if not re.fullmatch(r"[A-Za-z0-9-]+",user):
        raise ValueError("Invalid GitHub username")
    out=[]
    for page in range(1,(limit+99)//100+1):
        rows=api(f"users/{user}/starred?per_page=100&page={page}")
        out.extend(r["full_name"] for r in rows if not r.get("private"))
        if len(rows)<100: break
    return out[:limit]
RULES=[
 ("ai-agents","computer-use",["computer use","computer-use","gui agent","skydive","desktop agent"]),
 ("ai-agents","coding-agents",["coding agent","coding-agent","code agent"]),
 ("ai-agents","skills-mcp",["model context protocol","mcp server","agent skills"]),
 ("ai-agents","agent-frameworks",["agent framework","multi-agent","agentic"]),
 ("ai-models","local-inference",["llama.cpp","local inference","ollama","llm inference"]),
 ("ai-models","llm",["large language model","language model","llm"]),
 ("video","restoration",["video restoration","video inpainting","subtitle removal"]),
 ("video","generation",["video generation","text-to-video"]),
 ("video","editing",["video editing","video editor"]),
 ("image","generation",["image generation","text-to-image"]),
 ("audio","speech",["speech recognition","text-to-speech","speech synthesis"]),
 ("graphics-3d","threejs",["three.js","threejs"]),
 ("graphics-3d","webgpu",["webgpu"]),
 ("game-development","engines",["game engine"]),
 ("frontend-design","ui",["ui library","ui components"]),
 ("frontend-design","design-systems",["design system"]),
 ("automation","scraping",["web scraping","web crawler","scraper"]),
 ("developer-tools","cli",["command line","cli tool"]),
 ("knowledge","awesome-lists",["awesome list","awesome-list"])
]
def classify(text):
    text=text.lower()
    matches=[]
    for c,s,words in RULES:
        hits=[w for w in words if w in text]
        if hits: matches.append((len(hits),c,s,hits))
    matches.sort(key=lambda x:-x[0])
    if not matches:
        return {"category":None,"subcategory":None,"evidence":[],"ambiguous":True}
    n,c,s,hits=matches[0]
    return {"category":c,"subcategory":s,"evidence":hits,"ambiguous":len(matches)>1 and matches[1][0]==n}
def candidate(name,fetch=api):
    info=fetch("repos/"+name)
    if info.get("private"): raise ValueError("Private repositories are excluded")
    actual=slug(info["full_name"])
    topics=info.get("topics") or []
    desc=info.get("description") or ""
    excerpt=""
    try:
        import base64
        rm=fetch("repos/"+actual+"/readme")
        if rm.get("encoding")=="base64":
            excerpt=base64.b64decode(rm["content"]).decode("utf-8",errors="replace")[:12000]
    except (HTTPError,ValueError,KeyError,OSError): pass
    guess=classify(" ".join([actual,desc,*topics,excerpt]))
    release=None
    assets=[]
    try:
        rel=fetch("repos/"+actual+"/releases/latest")
        release={"version":rel["tag_name"],"url":rel["html_url"],"published_at":rel.get("published_at")}
        for x in rel.get("assets",[]):
            n=x["name"]
            if re.search(r"\.(msi|exe|msix|appx)$",n,re.I) or (re.search(r"win(dows)?",n,re.I) and n.lower().endswith(".zip")):
                digest=x.get("digest") or ""
                assets.append({"name":n,"url":x["browser_download_url"],"size_bytes":x.get("size"),"sha256":digest[7:] if re.fullmatch(r"sha256:[0-9a-fA-F]{64}",digest) else None})
    except HTTPError as e:
        if e.code!=404: raise
    license=(info.get("license") or {}).get("spdx_id") or "未知"
    return {"id":"IN-"+hashlib.sha256(actual.encode()).hexdigest()[:12],"repository":"https://github.com/"+actual,"name":info["name"],"description":desc,"topics":topics,"language":info.get("language"),"stars":info.get("stargazers_count"),"pushed_at":info.get("pushed_at"),"archived":bool(info.get("archived")),"license":license,"suggestion":guess,"release":release,"assets":assets,"collected_at":now(),"status":"pending"}
def ingest(args):
    data=read("registry.json")
    box=read("inbox.json")
    known={slug(p["repository"]) for p in data["resources"] if urlsplit(p["repository"]).netloc.lower()=="github.com"}
    seen={slug(p["repository"]) for p in box["candidates"]}
    values=list(args.urls)
    if args.file: values+=Path(args.file).read_text(encoding="utf-8-sig").splitlines()
    if args.stars: values+=stars(args.stars,args.limit)
    if not values: raise ValueError("Provide URLs, --file or --stars")
    added=0
    for value in values:
        if not value.strip() or value.lstrip().startswith("#"): continue
        try:
            s=slug(value)
            if s in known or s in seen: print("Skip duplicate:",s);continue
            c=candidate(s)
            actual=slug(c["repository"])
            if actual in known or actual in seen: print("Skip redirected duplicate:",actual);continue
            box["candidates"].append(c);seen.add(actual);added+=1
        except (ValueError,KeyError,OSError) as e:
            print("Skipped:",value.strip(),type(e).__name__,str(e)[:160])
    write("inbox.json",box)
    print("Added",added,"pending candidates. Run python scripts/build.py.")
def decide(args):
    box=read("inbox.json")
    c=next((x for x in box["candidates"] if x["id"]==args.id),None)
    if not c or c["status"]!="pending": raise ValueError("Candidate must be pending")
    if args.command=="reject":
        c.update(status="rejected",reviewed_at=now())
        write("inbox.json",box);return
    data=read("registry.json")
    if any(build.canonical(p["repository"])==build.canonical(c["repository"]) for p in data["resources"]): raise ValueError("Already registered")
    category,sub=args.category,args.subcategory
    if not any(x["id"]==category and sub in x["subcategories"] for x in data["categories"]): raise ValueError("Invalid category")
    if not args.description.strip(): raise ValueError("Reviewed description required")
    idx=max([int(x["id"].split("-")[-1]) for x in data["resources"]]+[0])+1
    rid=f"OSH-{idx:06d}"; stamp=now()
    name=slug(c["repository"]).replace("/","--")
    path=f"projects/{category}/{sub}/{name}.md"
    if (ROOT/path).exists(): raise ValueError("Document already exists")
    release=c.get("release") or {}
    p={"id":rid,"name":c["name"],"category":category,"subcategory":sub,"types":args.type,"platforms":args.platform,"tags":c["topics"],"registered_at":stamp,"status":"待测试","license":c["license"],"version":release.get("version") or "未知","description":args.description,"use_cases":args.use_case,"repository":c["repository"],"release":release.get("url"),"latest":c["repository"]+"/releases/latest","document":path}
    p["summary"]=p["description"]
    if args.asset:
        a=next((a for a in c["assets"] if a["name"]==args.asset),None)
        if not a: raise ValueError("Asset not found in candidate")
        p.update(download=a["url"],sha256=a["sha256"],size_bytes=a["size_bytes"])
    md=f"# {p['name']}\n\n- 编号：{rid}\n- 登记时间：{stamp}\n- 分类：{category} / {sub}\n- 类型：{', '.join(p['types'])}\n- 平台：{', '.join(p['platforms'])}\n- 协议：{p['license']}\n- 版本：{p['version']}\n- 状态：待测试\n\n## 项目介绍\n\n{p['description']}\n\n## 官方来源\n\n- [源码仓库]({p['repository']})\n"
    md=md.replace("## 官方来源","\n## 使用场景\n\n"+"\n".join("- "+x for x in p["use_cases"])+"\n\n## 官方来源")
    if p.get("release"): md+=f"- [登记发布]({p['release']})\n"
    if p.get("download"): md+=f"- [登记安装包]({p['download']})\n- SHA256：{p.get('sha256') or '未知'}\n"
    md+="\n## 使用记录\n\n已审核登记；未实机安装或审计。安装前核验官方来源、签名与权限。\n"
    target=ROOT/path;target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(md,encoding="utf-8")
    data["resources"].append(p)
    try: build.validate(data)
    except Exception:
        target.unlink()
        raise
    c.update(status="approved",reviewed_at=now(),resource_id=rid)
    write("registry.json",data);write("inbox.json",box)
    print("Registered",rid,"; run python scripts/build.py to sync README and HTML before committing.")
def main():
    parser=argparse.ArgumentParser()
    cmd=parser.add_subparsers(dest="command",required=True)
    i=cmd.add_parser("import");i.add_argument("urls",nargs="*");i.add_argument("--file");i.add_argument("--stars");i.add_argument("--limit",type=int,default=50)
    a=cmd.add_parser("approve");a.add_argument("id");a.add_argument("--category",required=True);a.add_argument("--subcategory",required=True);a.add_argument("--description",required=True);a.add_argument("--use-case",action="append",required=True);a.add_argument("--type",action="append",required=True,choices=sorted(build.TYPES));a.add_argument("--platform",action="append",required=True);a.add_argument("--asset")
    d=cmd.add_parser("reject");d.add_argument("id")
    args=parser.parse_args()
    if args.command=="import":
        if not 1<=args.limit<=500: parser.error("limit must be 1–500")
        ingest(args)
    else: decide(args)
if __name__=="__main__":
    main()
