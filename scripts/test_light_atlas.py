import unittest
from urllib.error import URLError
from track_releases import check_metrics
from build import validate_metrics, validate_content

class LightAtlasTests(unittest.TestCase):
    def setUp(self):
        self.p={"id":"OSH-000001","repository":"https://github.com/owner/repo"}
    def test_zero_is_valid(self):
        r=check_metrics(self.p,lambda s:{"stargazers_count":0,"forks_count":0},None,"now")
        self.assertEqual((r["stars"],r["metrics_state"]),(0,"ok"))
    def test_failure_retains_previous(self):
        def fail(s): raise URLError("offline")
        old={**self.p,"stars":15,"forks":2,"metrics_checked_at":"old"}
        r=check_metrics(self.p,fail,old,"now")
        self.assertEqual((r["stars"],r["metrics_state"],r["metrics_checked_at"]),(15,"stale","old"))
        validate_metrics({"schema_version":2,"resources":[{**self.p,**r}]})
    def test_failure_without_snapshot(self):
        def fail(s): raise URLError("offline")
        r=check_metrics(self.p,fail,None,"now")
        self.assertIsNone(r["stars"])
        self.assertEqual(r["metrics_state"],"error")
    def test_metrics_negative_rejected(self):
        with self.assertRaises(ValueError):
            validate_metrics({"schema_version":2,"resources":[{**self.p,"stars":-1}]})
    def test_related_id_rejected(self):
        p={**self.p,"description":"说明","related_ids":["OSH-999999"]}
        with self.assertRaises(ValueError): validate_content({"resources":[p]},{p["id"]})
