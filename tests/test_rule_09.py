import unittest
from terraguard_iac.models.asset import Asset
from terraguard_iac.rules.rule_09 import Rule09
class TestRule09(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'kms_missing': True}); self.assertIsNotNone(Rule09().evaluate(asset))
