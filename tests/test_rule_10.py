import unittest
from terraguard_iac.models.asset import Asset
from terraguard_iac.rules.rule_10 import Rule10
class TestRule10(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'metadata_v1': True}); self.assertIsNotNone(Rule10().evaluate(asset))
