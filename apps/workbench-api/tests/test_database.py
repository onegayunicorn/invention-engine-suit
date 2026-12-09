import tempfile,unittest
from pathlib import Path
from invention_engine.database import Store
class StoreTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.s=Store(Path(self.tmp.name)/"db.sqlite")
  self.p=self.s.create({"name":"Test rig","brief":"test"})
 def tearDown(self):self.tmp.cleanup()
 def test_component(self):
  c=self.s.add_component(self.p["id"],{"code":"C1","name":"Frame","role":"Supports"})
  self.assertEqual(c["name"],"Frame")
 def test_claim_defaults_unknown(self):
  c=self.s.add_claim(self.p["id"],{"statement":"Output is 10 units"})
  self.assertEqual(c["classification"],"UNKNOWN")
 def test_snapshot(self):
  r=self.s.snapshot(self.p["id"],"Baseline");self.assertEqual(r["label"],"Baseline")
if __name__=="__main__":unittest.main()
