import unittest
from terraguard_iac.models.asset import Asset
from terraguard_iac.rules.rule_04 import Rule04
class TestRule04(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'iam_admin': True}); self.assertIsNotNone(Rule04().evaluate(asset))
