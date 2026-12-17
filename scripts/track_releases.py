"""Fetch public GitHub release metadata, never download or install assets."""
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

ROOT=Path(__file__).resolve().parents[1]

def repo_slug(url):
    u=urlsplit(url)
    if u.scheme!="https" or u.netloc.lower()!="github.com":
        return None
    path=u.path.strip("/").removesuffix(".git")
    return path if re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+",path) else None

def check(p, fetch):
    result=dict(id=p["id"],repository=p["repository"],registered_version=p["version"],state="unsupported",latest_version=None,published_at=None,release=None,assets=[],error=None)
    slug=repo_slug(p["repository"])
    if not slug:
        return result
    try:
        release=fetch(slug)
        tag=release["tag_name"]
        result.update(state="same" if tag==p["version"] else "different",latest_version=tag,published_at=release.get("published_at"),release=release.get("html_url"))
        for a in release.get("assets",[]):
            name=a["name"]
            if not re.search(r"\.(msi|exe|msix|msixbundle|appx|appxbundle)$",name,re.I) and not (re.search(r"win(dows)?",name,re.I) and name.lower().endswith(".zip")):
                continue
            digest=a.get("digest") or ""
            result["assets"].append(dict(name=name,url=a["browser_download_url"],size_bytes=a.get("size"),sha256=digest[7:] if re.fullmatch(r"sha256:[a-fA-F0-9]{64}",digest) else None))
    except HTTPError as e:
        result["state"]="no_release" if e.code==404 else "error"
        result["error"]=f"GitHub HTTP {e.code}"
    except (URLError,TimeoutError,ValueError,KeyError,TypeError,OSError) as e:
        result["state"]="error"
        result["error"]=type(e).__name__
    return result

def fetch(slug):
    headers={"Accept":"application/vnd.github+json","User-Agent":"OpenSourceHub-release-monitor"}
    # Optional token is only sent to the fixed GitHub API host.
    token=os.getenv("GH_TOKEN")
    if token:
        headers["Authorization"]="Bearer "+token
    req=Request("https://api.github.com/repos/"+slug+"/releases/latest",headers=headers)
    with urlopen(req,timeout=20) as response:
        return json.load(response)

def main():
    catalog=json.loads((ROOT/"registry.json").read_text(encoding="utf-8"))
    rows=[check(p,fetch) for p in catalog["resources"]]
    output={"schema_version":1,"checked_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),"resources":rows}
    (ROOT/"updates.json").write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("Checked",len(rows),"resources;",sum(p["state"]=="different" for p in rows),"different release tags;",sum(p["state"]=="error" for p in rows),"errors.")
    # Error states are shown explicitly, not represented as 'up to date'.

if __name__=="__main__":
    main()
