import unittest
from terraguard_iac.models.asset import Asset
from terraguard_iac.rules.rule_02 import Rule02
class TestRule02(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'encryption': False}); self.assertIsNotNone(Rule02().evaluate(asset))
