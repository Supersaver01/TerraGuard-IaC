import unittest
from terraguard_iac.models.asset import Asset
from terraguard_iac.rules.rule_01 import Rule01
class TestRule01(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'s3_public': True}); self.assertIsNotNone(Rule01().evaluate(asset))
