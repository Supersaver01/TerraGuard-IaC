import unittest
from terraguard_iac.models.asset import Asset
from terraguard_iac.rules.rule_08 import Rule08
class TestRule08(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'versioning': False}); self.assertIsNotNone(Rule08().evaluate(asset))
