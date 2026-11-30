import unittest
from scripts.build_consumer_catalog import build
class CatalogTest(unittest.TestCase):
    def test_catalog_does_not_claim_offline_data(self):
        result=build([{"id":"mdt","kind":"terrain","status":"catalogued"}])
        self.assertFalse(result["consumers"]["hidraulica"][0]["offlineAvailable"])
        self.assertEqual(result["consumers"]["train-live"],[])
if __name__=="__main__":
    unittest.main()
