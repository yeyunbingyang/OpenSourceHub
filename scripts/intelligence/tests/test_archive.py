import tempfile
import unittest
from pathlib import Path
from scripts.intelligence.archive import ingest,read,bounds,bundle
from datetime import date

def batch(day,tag,status="success"):
    stamp=day+"T01:37:00+00:00"
    item={"repository":"octo/project","github_id":1,"url":"https://github.com/octo/project","stars":12,"forks":1,"stars_delta":2,"rank":1}
    s={"snapshot_id":tag+"-daily","source_id":"trending-daily","source_url":"https://github.com/trending?since=daily","period":"daily","status":status,"items":[item] if status=="success" else [],"item_count":1 if status=="success" else 0,"collected_at":stamp,"error":None if status=="success" else "http_403"}
    ok=int(status=="success")
    return {"schema_version":1,"run_id":tag,"collected_at":stamp,"snapshots":[s],"media":[],"summary":{"attempted_sources":1,"success":ok,"partial":0,"error":1-ok,"success_rate":100*ok,"usable_rate":100*ok}}

class ArchiveTests(unittest.TestCase):
    def test_calendar_boundaries(self):
        self.assertEqual(bounds("weekly",date(2026,12,21)),(date(2026,12,21),date(2026,12,27)))
        self.assertEqual(bounds("monthly",date(2028,2,1))[1],date(2028,2,29))
    def test_history_failure_and_period_close(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            a=batch("2026-12-20","a");ingest(root,a)
            first=list((root/"reports/daily").glob("*.json"))[0]
            old=first.read_bytes()
            ingest(root,batch("2026-12-21","b","error"))
            self.assertEqual(first.read_bytes(),old)
            latest=read(root/"intelligence/latest.json")["sources"]["trending-daily"]
            self.assertEqual(latest["latest_attempt"]["status"],"error")
            self.assertEqual(latest["snapshot"]["status"],"success")
            index=read(root/"reports/index.json")["reports"]
            self.assertTrue(any(r["period"]=="weekly" and r["finalized"] for r in index))
            self.assertTrue(any(r["period"]=="monthly" and not r["finalized"] for r in index))
            ingest(root,batch("2027-01-01","c"))
            self.assertTrue(any(r["period"]=="monthly" and r["finalized"] for r in read(root/"reports/index.json")["reports"]))
    def test_reject_changed_batch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);a=batch("2026-12-18","a");ingest(root,a)
            with self.assertRaises(ValueError):
                ingest(root,batch("2026-12-18","a","error"))
    def test_no_fabricated_reports(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/"intelligence").mkdir()
            (root/"intelligence/sources.json").write_text('{"sources":[]}',encoding="utf-8")
            b=bundle(root,{"resources":[]},{"candidates":[]})
            self.assertIsNone(b["latest"])
            self.assertEqual(b["reports"],[])
