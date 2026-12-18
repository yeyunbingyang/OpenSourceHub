import json
import unittest
import httpx
from scripts.intelligence.trending import parse_trending_html,parse_count,TrendingCollectionError
from scripts.intelligence.collect import collect_source,feed_rows,repo_from_api,enrich,Fetcher,FetchError
from scripts.intelligence.scoring import rank_recommendations

HTML="""<article class="Box-row"><h2><a href="/octo/alpha">alpha</a></h2>
<a href="/octo/alpha/stargazers">12,345</a><a href="/octo/alpha/forks">0</a><span>0 stars today</span></article>
<article class="Box-row"><p>invalid</p></article>
<article class="Box-row"><h2><a href="/octo/beta">beta</a></h2>
<a href="/octo/beta/stargazers">2.4k</a></article>"""
STAMP="2026-12-18T01:37:00+00:00"

def snap(id,period,stamp,items):
    return {"source_id":"trending-"+period if period else "stars-top100","snapshot_id":id,"status":"success","period":period,"collected_at":stamp,"items":items}

class EngineTests(unittest.TestCase):
    def test_trending_zero_unknown_rank(self):
        r=parse_trending_html(HTML,"daily")
        self.assertEqual((r.card_count,r.skipped_count),(3,1))
        self.assertEqual((r.items[0].stars_count,r.items[0].forks_count,r.items[0].stars_delta),(12345,0,0))
        self.assertEqual((r.items[1].rank,r.items[1].stars_count,r.items[1].stars_delta,r.items[1].forks_count),(3,2400,None,None))
        self.assertIsNone(parse_count("unknown"))
    def test_week_month(self):
        for period,phrase in [("weekly","stars this week"),("monthly","stars this month")]:
            self.assertEqual(parse_trending_html(HTML.replace("0 stars today","123 "+phrase),period).items[0].stars_delta,123)
    def test_no_cards(self):
        with self.assertRaises(TrendingCollectionError):
            parse_trending_html("<html>challenge</html>","daily")
    def test_partial_and_error(self):
        s={"id":"daily","kind":"trending","period":"daily","url":"https://github.com/trending?since=daily"}
        r=collect_source(s,lambda u,p:(HTML.encode(),1),STAMP,"test")
        self.assertEqual((r["status"],r["item_count"],r["expected_count"]),("partial",2,3))
        r=collect_source(s,lambda u,p:(b"<html>challenge</html>",1),STAMP,"test")
        self.assertEqual(r["status"],"error")
    def test_feed(self):
        s={"id":"feed","limit":20}
        rss=b"""<rss><channel><item><title>Test</title><link>https://example.org/a#part</link><pubDate>Fri, 18 Dec 2026 01:00:00 GMT</pubDate></item><item><title>Missing date</title><link>https://example.org/b</link></item></channel></rss>"""
        rows,invalid,total=feed_rows(s,rss)
        self.assertEqual((len(rows),invalid,total),(1,1,2))
        self.assertEqual(rows[0]["url"],"https://example.org/a")
        self.assertIsNone(rows[0]["summary"])
    def test_atom_dtd(self):
        rows,_,_=feed_rows({"id":"atom","limit":20},b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>T</title><link href="https://example.org/t"/><published>2026-12-18T01:00:00Z</published></entry></feed>')
        self.assertEqual(len(rows),1)
        with self.assertRaises(ValueError):
            feed_rows({"id":"x","limit":20},b'<!DOCTYPE rss><rss/>')
    def test_api_public_only(self):
        row={"id":123,"full_name":"octo/alpha","private":False,"stargazers_count":0,"forks_count":0}
        self.assertEqual(repo_from_api(row)["stars"],0)
        with self.assertRaises(ValueError):
            repo_from_api({**row,"private":True})
    def test_incomplete_search(self):
        s={"id":"stars-top100","kind":"stars","url":"https://api.github.com/search/repositories","limit":100}
        row={"id":1,"full_name":"octo/alpha","private":False,"stargazers_count":123}
        r=collect_source(s,lambda u,p:(json.dumps({"total_count":1000,"incomplete_results":True,"items":[row]}).encode(),1),STAMP,"test")
        self.assertEqual(r["status"],"partial")
    def test_identity_enrichment(self):
        row={"repository":"Octo/Alpha","github_id":None,"stars":12,"stars_delta":3,"rank":1}
        api={"id":1,"full_name":"octo/alpha","private":False,"stargazers_count":13}
        repos,meta=enrich([{"source_id":"trending-daily","items":[row]}],lambda u,p:(json.dumps(api).encode(),1))
        self.assertEqual((row["github_id"],row["stars"],row["stars_delta"]),(1,12,3))
        self.assertEqual((len(repos),meta["resolved"]),(1,1))
    def test_cold_start_and_no_double_count(self):
        p={"repository":"octo/alpha","github_id":1,"stars":100}
        r=rank_recommendations([snap("1","daily",STAMP,[p]),snap("2","daily",STAMP,[p]),snap("3",None,STAMP,[p])],STAMP)
        self.assertEqual(r["coverage"]["daily"]["sample_count"],1)
        self.assertTrue(r["items"][0]["provisional"])
        self.assertIsNone(r["items"][0]["scores"]["daily"])
        self.assertEqual(r["items"][0]["labels"],[])
    def test_mature_scores(self):
        p={"repository":"octo/alpha","github_id":1,"stars":100}
        records=[snap(str(i),"daily",f"2026-12-{i:02}T01:37:00+00:00",[p]) for i in range(9,19)]
        records.append(snap("stars",None,STAMP,[p]))
        r=rank_recommendations(records,STAMP)["items"][0]
        self.assertEqual(r["score"],100)
        self.assertEqual(r["effective_weights"],{"stars":0.666667,"daily":0.333333})
        self.assertIn("priority",r["labels"])

    def test_same_site_feed_redirect(self):
        seen=[]
        def response(request):
            seen.append(str(request.url))
            self.assertNotIn("Authorization",request.headers)
            if request.url.path=="/feed/":
                return httpx.Response(301,headers={"Location":"/feed"})
            return httpx.Response(200,content=b"ok")
        f=Fetcher()
        f.client.close()
        f.client=httpx.Client(transport=httpx.MockTransport(response))
        try:
            self.assertEqual(f.get("https://github.blog/feed/"),(b"ok",2))
            self.assertEqual(seen,["https://github.blog/feed/","https://github.blog/feed"])
        finally:
            f.close()
    def test_redirect_boundary(self):
        for origin,target in [("https://github.blog/feed/","https://example.com/feed"),("https://github.blog/feed/","http://github.blog/feed"),("https://api.github.com/repos/octo/alpha","https://api.github.com/repos/octo/beta")]:
            f=Fetcher()
            f.client.close()
            f.client=httpx.Client(transport=httpx.MockTransport(lambda req:httpx.Response(301,headers={"Location":target})))
            try:
                with self.assertRaisesRegex(FetchError,"redirect_rejected"):
                    f.get(origin)
            finally:
                f.close()
