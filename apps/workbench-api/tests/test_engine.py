import unittest
from invention_engine.engine import explore,markdown
class Tests(unittest.TestCase):
 def test_explore(self):
  x=explore("Portable water filtration repair tool")
  self.assertEqual(len(x),3);self.assertEqual(len({v["name"] for v in x}),3)
  self.assertTrue(all(v["confidence"]=="HYPOTHETICAL" for v in x))
 def test_empty(self):
  with self.assertRaises(ValueError):explore("")
 def test_export_boundary(self):
  p={"id":"INV-X","name":"X","brief":"brief","purpose":"","concepts":[],"components":[],"claims":[],"design_dna":{}}
  self.assertIn("does not certify feasibility",markdown(p))
if __name__=="__main__":unittest.main()
