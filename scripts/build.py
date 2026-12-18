"""Validate catalog and reproducibly build the offline HTML index (stdlib only)."""
from pathlib import Path
from datetime import datetime, timedelta
from urllib.parse import urlsplit
import argparse
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
TYPES = {"开源项目", "桌面软件", "CLI 工具", "Web 应用", "模型", "框架/库", "插件", "知识资源"}
STATES = {"待测试", "测试中", "在用", "归档"}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def https(url):
    if not isinstance(url, str):
        return False
    u = urlsplit(url)
    return u.scheme == "https" and bool(u.hostname) and not u.username and not u.password

def canonical(url):
    u = urlsplit(url)
    path = u.path.rstrip("/")
    if u.hostname.lower() == "github.com":
        path = path.lower().removesuffix(".git")
    return (u.hostname.lower(), path)

def validate(data):
    require(data.get("schema_version") in (1, 2), "Unsupported schema")
    cats = {}
    for c in data["categories"]:
        key = c["id"]
        require(re.fullmatch(r"[a-z0-9-]+", key) and key not in cats, f"Invalid category: {key}")
        require(isinstance(c["name"], str) and c["name"].strip(), f"Missing category name: {key}")
        subs = c["subcategories"]
        require(isinstance(subs, list) and subs and all(isinstance(s,str) and re.fullmatch(r"[a-z0-9-]+",s) for s in subs) and len(subs)==len(set(subs)), f"Invalid subcategories: {key}")
        cats[key] = subs
    ids, repos, docs = set(), set(), set()
    for p in data["resources"]:
        rid = p["id"]
        require(re.fullmatch(r"OSH-\d{6}", rid) and rid != "OSH-000000" and rid not in ids, f"Invalid or duplicate ID: {rid}")
        ids.add(rid)
        for key in ("name","license","version","description"):
            require(isinstance(p.get(key),str) and p[key].strip(), f"{rid}: missing {key}")
        cases=p.get("use_cases")
        require(isinstance(cases,list) and cases and all(isinstance(v,str) and v.strip() for v in cases), f"{rid}: missing use cases")
        require(p["category"] in cats and p["subcategory"] in cats[p["category"]], f"{rid}: unknown classification")
        for key in ("types","platforms","tags"):
            values=p[key]
            require(isinstance(values,list) and all(isinstance(v,str) and v.strip() for v in values) and len(set(values))==len(values), f"{rid}: invalid {key}")
        require(p["types"] and set(p["types"]) <= TYPES and p["platforms"], f"{rid}: invalid type/platform")
        require(p["status"] in STATES, f"{rid}: invalid state")
        stamp=datetime.fromisoformat(p["registered_at"])
        require(stamp.utcoffset()==timedelta(hours=8), f"{rid}: registration must use +08:00")
        require(https(p["repository"]), f"{rid}: invalid official URL")
        repo=canonical(p["repository"])
        require(repo not in repos, f"{rid}: duplicate repository")
        repos.add(repo)
        for key in ("website","release","latest","download"):
            require(not p.get(key) or https(p[key]), f"{rid}: invalid {key} URL")
        require(not p.get("sha256") or re.fullmatch(r"[a-fA-F0-9]{64}",p["sha256"]), f"{rid}: invalid SHA256")
        require(not p.get("sha256") or p.get("download"), f"{rid}: hash without download")
        require(p.get("size_bytes") is None or (type(p["size_bytes"]) is int and p["size_bytes"]>0 and p.get("download")), f"{rid}: invalid size")
        path=p["document"]
        prefix=f"projects/{p['category']}/{p['subcategory']}/"
        require(path.startswith(prefix) and re.fullmatch(r"projects/[a-z0-9-]+/[a-z0-9-]+/[a-z0-9_-]+\.md",path) and path not in docs, f"{rid}: invalid document path")
        docs.add(path)
        doc=ROOT/path
        require(doc.is_file() and doc.resolve().is_relative_to(ROOT), f"{rid}: missing document")
        body=doc.read_text(encoding="utf-8")
        require(rid in body and p["registered_at"] in body, f"{rid}: Markdown ID/time mismatch")
        require("## 使用场景" in body, f"{rid}: Markdown missing use cases")
    validate_content(data, ids)
    return len(ids)

def validate_content(data, ids):
    """校验可选 V2 字段；旧档案保持兼容。"""
    for p in data["resources"]:
        rid=p["id"]
        for key in ("highlights","requirements","related_ids"):
            values=p.get(key,[])
            require(isinstance(values,list) and all(isinstance(x,str) and x.strip() for x in values),f"{rid}: invalid {key}")
        require(set(p.get("related_ids",[])) <= ids-{rid},f"{rid}: invalid related IDs")
        require(isinstance(p.get("summary",p["description"]),str) and p.get("summary",p["description"]).strip(),f"{rid}: invalid summary")
        groups=p.get("tag_groups",{})
        require(isinstance(groups,dict) and all(k in ("function","technology") and isinstance(v,list) and all(isinstance(x,str) and x in p["tags"] for x in v) for k,v in groups.items()),f"{rid}: invalid tag groups")
        downloads=p.get("downloads",[])
        require(isinstance(downloads,list),f"{rid}: invalid downloads")
        seen=set(); primaries=0
        for d in downloads:
            require(isinstance(d,dict) and https(d.get("url")) and https(d.get("release")),f"{rid}: invalid asset URL")
            require(d["url"] not in seen and d.get("version")==p["version"],f"{rid}: duplicate or mismatched download")
            seen.add(d["url"])
            require(d.get("platform") in p["platforms"] and d.get("kind") in ("installer","portable","archive") and isinstance(d.get("arch"),str) and d.get("arch") and isinstance(d.get("name"),str) and d.get("name"),f"{rid}: invalid asset metadata")
            require(type(d.get("primary")) is bool,f"{rid}: invalid primary")
            primaries+=int(d["primary"])
            require(d.get("size_bytes") is None or type(d["size_bytes"]) is int and d["size_bytes"]>0,f"{rid}: invalid asset size")
            require(not d.get("sha256") or re.fullmatch(r"[a-fA-F0-9]{64}",d["sha256"]),f"{rid}: invalid asset hash")
            if d["primary"]: require(d["url"]==p.get("download"),f"{rid}: primary link mismatch")
        require(primaries<=1,f"{rid}: multiple primary downloads")

def validate_metrics(updates):
    require(updates.get("schema_version") in (1,2),"Invalid update schema")
    for row in updates["resources"]:
        for key in ("stars","forks"):
            v=row.get(key)
            require(v is None or type(v) is int and v>=0,f"Invalid {key} for {row['id']}")
        require(row.get("metrics_state","unseen") in ("ok","error","stale","unsupported","unseen"),"Invalid metrics state")
        if row.get("metrics_state") in ("ok","stale"):
            require(row.get("metrics_checked_at") and type(row.get("stars")) is int and type(row.get("forks")) is int,"Missing successful metrics snapshot")

def readme_catalog(data):
    def cell(v):
        return str(v).replace("|",r"\|").replace("\r"," ").replace("\n"," ")
    lines=["<!-- catalog:begin -->","| 名称 | 项目说明 | 使用场景 | 功能分类 | 资源类型 | 登记日期 | 下载 |","| --- | --- | --- | --- | --- | --- | --- |"]
    cats={c["id"]:c["name"] for c in data["categories"]}
    for p in data["resources"]:
        primary=next((d for d in p.get("downloads",[]) if d.get("primary")), {})
        label={"portable":"免安装包","archive":"压缩包"}.get(primary.get("kind"),"安装包")
        download=f"[{label} {cell(p['version'])}]({p['download']})" if p.get("download") else "—"
        values=[f"[{cell(p['name'])}]({p['document']})",cell(p["description"]),cell("；".join(p["use_cases"])),cell(cats[p["category"]]+" / "+p["subcategory"]),cell("、".join(p["types"])),p["registered_at"][:10],download]
        lines.append("| "+" | ".join(values)+" |")
    return "\n".join(lines+["<!-- catalog:end -->"])

def sync_readme(data,check):
    target=ROOT/"README.md"
    original=target.read_text(encoding="utf-8")
    begin,end="<!-- catalog:begin -->","<!-- catalog:end -->"
    require(original.count(begin)==1 and original.count(end)==1 and original.index(begin)<original.index(end),"Invalid README catalog markers")
    updated=original[:original.index(begin)]+readme_catalog(data)+original[original.index(end)+len(end):]
    if check:
        require(original==updated,"Stale README resource table; run python scripts/build.py")
    elif updated!=original:
        target.write_text(updated,encoding="utf-8",newline="\n")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--check",action="store_true",help="Verify generated output is up to date")
    args=parser.parse_args()
    data=json.loads((ROOT/"registry.json").read_text(encoding="utf-8"))
    count=validate(data)
    sync_readme(data,args.check)
    template=(ROOT/"templates/index.html").read_text(encoding="utf-8")
    require(template.count("__DATA__")==1,"Invalid template marker")
    page=template.replace("__DATA__",json.dumps(data,ensure_ascii=False,indent=2).replace("<",r"\u003c"))
    require(template.count("__BUNDLE__")==1,"Invalid document bundle marker")
    paths=[p["document"] for p in data["resources"]]+["AGENTS.md","categories/README.md","docs/maintenance.md","templates/resource.md"]
    bundle={"documents":{p:(ROOT/p).read_text(encoding="utf-8") for p in paths},"history":json.loads((ROOT/"docs/versions.json").read_text(encoding="utf-8")),"updates":json.loads((ROOT/"updates.json").read_text(encoding="utf-8")),"inbox":json.loads((ROOT/"inbox.json").read_text(encoding="utf-8"))}
    bundle["legacy_template"]=(ROOT/"templates/maintenance.html").read_text(encoding="utf-8")
    from intelligence.archive import bundle as report_bundle
    bundle["intelligence"]=report_bundle(ROOT,data,bundle["inbox"])
    validate_metrics(bundle["updates"])
    require(bundle["inbox"].get("schema_version")==1,"Invalid inbox schema")
    pending_ids=set()
    for c in bundle["inbox"]["candidates"]:
        require(re.fullmatch(r"IN-[a-f0-9]{12}",c["id"]) and c["id"] not in pending_ids,"Invalid or duplicate inbox ID")
        pending_ids.add(c["id"])
        require(c["status"] in {"pending","approved","rejected"} and https(c["repository"]),"Invalid inbox status or URL")
        if c["status"]=="approved":
            require(any(p["id"]==c.get("resource_id") for p in data["resources"]),"Missing approved resource")
    page=page.replace("__BUNDLE__",json.dumps(bundle,ensure_ascii=False,indent=2).replace("<",r"\u003c"))
    prompts=json.loads((ROOT/"prompts/prompts.json").read_text(encoding="utf-8"))
    require(prompts.get("schema_version")==1 and isinstance(prompts.get("prompts"),list),"Invalid prompt library schema")
    require(len(prompts["prompts"])==1,"Exactly one repository maintenance prompt is required")
    prompt_ids=set()
    for item in prompts["prompts"]:
        require(all(isinstance(item.get(k),str) and item[k].strip() for k in ("id","title","category","description","content")),"Invalid prompt entry")
        require(item["id"] not in prompt_ids,"Duplicate prompt ID")
        prompt_ids.add(item["id"])
        require(isinstance(item.get("tags"),list) and all(isinstance(tag,str) and tag.strip() for tag in item["tags"]),"Invalid prompt tags")
    page=page.replace("__PROMPTS__",json.dumps(prompts,ensure_ascii=False,indent=2).replace("<",r"\u003c"))
    target=ROOT/"index.html"
    if args.check:
        require(target.is_file(), "Missing index.html; run python scripts/build.py")
        actual=target.read_text(encoding="utf-8")
        if actual != page:
            pos=next((i for i,(a,b) in enumerate(zip(actual,page)) if a!=b),min(len(actual),len(page)))
            print(f"index.html mismatch at byte {pos}; actual length={len(actual)}, expected length={len(page)}",file=sys.stderr)
            print("actual:   "+repr(actual[max(0,pos-80):pos+160]),file=sys.stderr)
            print("expected: "+repr(page[max(0,pos-80):pos+160]),file=sys.stderr)
            raise ValueError("Stale index.html; run python scripts/build.py")
    else:
        target.write_text(page,encoding="utf-8",newline="\n")

    print(f"Validated {count} resources / {len(data['categories'])} categories; HTML {'checked' if args.check else 'built'}.")

if __name__=="__main__":
    try:
        main()
    except (ValueError,KeyError,TypeError,OSError) as exc:
        print(f"Catalog error: {exc}",file=sys.stderr)
        sys.exit(1)
