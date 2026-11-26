import unittest
from terraguard_iac.models.asset import Asset
from terraguard_iac.rules.rule_03 import Rule03
class TestRule03(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'security_group_open': True}); self.assertIsNotNone(Rule03().evaluate(asset))
