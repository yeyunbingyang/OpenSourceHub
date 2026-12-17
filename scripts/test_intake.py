import unittest
from intake import slug,classify,candidate

class IntakeTests(unittest.TestCase):
    def test_normalize(self):
        self.assertEqual(slug("https://github.com/OWNER/Repo.git"),"owner/repo")
        self.assertEqual(slug("OWNER/Repo"),"owner/repo")
        for x in ["https://example.com/a/b","https://github.com/a/b/issues","../x","a/..","a/."]:
            with self.assertRaises(ValueError): slug(x)
    def test_classify(self):
        self.assertEqual(classify("Computer use desktop agent")["subcategory"],"computer-use")
        self.assertIsNone(classify("unclassified unknown")["category"])
        self.assertTrue(classify("three.js webgpu")["ambiguous"])
    def test_candidate(self):
        def fetch(path):
            if path.endswith("/readme"): return {}
            if path.endswith("/latest"):
                return {"tag_name":"v1","html_url":"https://github.com/a/b/releases/tag/v1","assets":[{"name":"x.msi","browser_download_url":"https://github.com/a/b/releases/download/v1/x.msi","size":1}]}
            return {"full_name":"a/b","name":"b","description":"GUI agent","topics":[],"stargazers_count":3}
        c=candidate("a/b",fetch)
        self.assertEqual(c["status"],"pending")
        self.assertEqual(c["suggestion"]["subcategory"],"computer-use")
        self.assertEqual(c["assets"][0]["name"],"x.msi")
        self.assertEqual(c["stars"],3)
