import unittest
from terraguard_iac.models.asset import Asset
from terraguard_iac.rules.rule_05 import Rule05
class TestRule05(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'logging': False}); self.assertIsNotNone(Rule05().evaluate(asset))
