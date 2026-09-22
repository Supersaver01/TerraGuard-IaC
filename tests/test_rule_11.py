import unittest
from terraguard_iac.models.asset import Asset
from terraguard_iac.rules.rule_11 import Rule11
class TestRule11(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'backup': False}); self.assertIsNotNone(Rule11().evaluate(asset))
