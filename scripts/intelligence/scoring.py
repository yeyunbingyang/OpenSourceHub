"""GitScout 1.0.0 评分迁移：候选池百分位、上榜频率、有效权重归一化。"""
from datetime import datetime, timedelta, timezone

def period_key(period, at):
    value=at.astimezone(timezone(timedelta(hours=8)))
    if period=="daily":
        return value.strftime("%Y-%m-%d")
    if period=="weekly":
        iso=value.isocalendar()
        return f"{iso.year}-W{iso.week:02d}"
    return value.strftime("%Y-%m")

ALGORITHM_VERSION = "gitscout-static-1.0.0"
WEIGHTS = {"stars": .30, "daily": .15, "weekly": .30, "monthly": .25}
WINDOWS = {"daily": (30,10), "weekly": (12,4), "monthly": (12,3)}

def identity(row):
    return "github:"+str(row["github_id"]) if type(row.get("github_id")) is int else "slug:"+row["repository"].casefold()

def rank_recommendations(snapshots, now):
    cutoff=datetime.fromisoformat(now)
    eligible=sorted([s for s in snapshots if s["status"]=="success" and datetime.fromisoformat(s["collected_at"])<=cutoff],key=lambda s:(s["collected_at"],s["snapshot_id"]),reverse=True)
    aliases={}
    for s in eligible:
        for row in s["items"]:
            if type(row.get("github_id")) is int:
                aliases.setdefault(row["repository"].casefold(),identity(row))
    def key(row):
        return identity(row) if type(row.get("github_id")) is int else aliases.get(row["repository"].casefold(),identity(row))
    windows={}
    for p,(limit,minimum) in WINDOWS.items():
        seen=set(); group=[]
        for s in eligible:
            if s.get("period")!=p:
                continue
            k=period_key(p,datetime.fromisoformat(s["collected_at"]))
            if k in seen:
                continue
            seen.add(k);group.append(s)
            if len(group)==limit:
                break
        windows[p]=group
    scan=next((s for s in eligible if s["source_id"]=="stars-top100" and cutoff-datetime.fromisoformat(s["collected_at"])<=timedelta(days=7)),None)
    pool={};star_values={}
    for s in sorted([s for group in windows.values() for s in group]+([scan] if scan else []),key=lambda s:(s["collected_at"],s["snapshot_id"]),reverse=True):
        for row in s["items"]:
            k=key(row);pool.setdefault(k,row)
            if type(row.get("stars")) is int:
                star_values.setdefault(k,row["stars"])
    ranked=sorted(star_values,key=lambda k:(-star_values[k],k))
    ranks={k:i+1 for i,k in enumerate(ranked)}
    coverage={p:{"sample_count":len(group),"minimum_samples":WINDOWS[p][1],"snapshot_ids":[s["snapshot_id"] for s in group]} for p,group in windows.items()}
    results=[]
    for k,row in pool.items():
        scores={"stars":100*(len(ranked)-ranks[k]+1)/len(ranked) if scan and k in ranks else None}
        appearances={}
        for p,group in windows.items():
            appearances[p]=sum(any(key(x)==k for x in s["items"]) for s in group)
            scores[p]=100*appearances[p]/len(group) if len(group)>=WINDOWS[p][1] else None
        active={p:v for p,v in scores.items() if v is not None}
        weight=sum(WEIGHTS[p] for p in active)
        total=round(sum(WEIGHTS[p]*v for p,v in active.items())/weight,2) if weight else None
        mature=len(active)>=2 and "stars" in active
        labels=[]
        if mature and total>=85:
            labels.append("priority")
        if mature and scores["daily"] is not None and scores["daily"]>=60 and scores["stars"]<=70:
            labels.append("emerging")
        if mature and scores["weekly"] is not None and scores["monthly"] is not None and scores["weekly"]>=60 and scores["monthly"]>=60:
            labels.append("stable")
        results.append({"repository_key":k,"repository":row["repository"],"score":total,"scores":scores,"effective_weights":{p:round(WEIGHTS[p]/weight,6) for p in active},"sample_count":{p:len(group) for p,group in windows.items()},"appearances":appearances,"labels":labels,"provisional":not mature,"reason":"样本不足，暂定评分" if not mature else "依据候选池 Stars 百分位与有效周期上榜比例"})
    results.sort(key=lambda r:(r["score"] is None,-(r["score"] or 0),r["repository_key"]))
    return {"algorithm_version":ALGORITHM_VERSION,"data_cutoff_at":now,"weights":WEIGHTS,"coverage":coverage,"stars_scan_id":scan["snapshot_id"] if scan else None,"candidate_count":len(pool),"items":results}
