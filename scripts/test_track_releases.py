import unittest
from urllib.error import HTTPError
from track_releases import check

P={"id":"OSH-000001","repository":"https://github.com/owner/repo","version":"v1"}
def release(slug):
    return {"tag_name":"v2","html_url":"https://github.com/owner/repo/releases/tag/v2","assets":[{"name":"win-x64.msi","browser_download_url":"https://github.com/owner/repo/releases/download/v2/win-x64.msi","size":123,"digest":"sha256:"+"a"*64},{"name":"source.tar.gz","browser_download_url":"https://github.com/owner/repo/releases/download/v2/source.tar.gz"}]}
class TrackingTests(unittest.TestCase):
    def test_difference(self):
        x=check(P,release)
        self.assertEqual(x["state"],"different")
        self.assertEqual(x["registered_version"],"v1")
        self.assertEqual(len(x["assets"]),1)
        self.assertEqual(x["assets"][0]["sha256"],"a"*64)
    def test_same(self):
        self.assertEqual(check(dict(P,version="v2"),release)["state"],"same")
    def test_error(self):
        def fail(slug):
            raise HTTPError("https://api.github.com",403,"forbidden",None,None)
        self.assertEqual(check(P,fail)["state"],"error")
    def test_no_release(self):
        def fail(slug):
            raise HTTPError("https://api.github.com",404,"missing",None,None)
        self.assertEqual(check(P,fail)["state"],"no_release")
    def test_unsupported(self):
        self.assertEqual(check(dict(P,repository="https://example.org/project"),release)["state"],"unsupported")
if __name__=="__main__":
    unittest.main()
