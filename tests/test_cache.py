import unittest
from terraguard_iac.engine.cache import ScanCache
class TestCache(unittest.TestCase):
    def test_round_trip(self):
        c=ScanCache(); c.set("k",1); self.assertEqual(c.get("k"),1); c.clear(); self.assertIsNone(c.get("k"))
