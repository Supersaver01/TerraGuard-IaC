import unittest
from terraguard_iac.models.asset import Asset
from terraguard_iac.rules.rule_06 import Rule06
class TestRule06(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'tls_version': 0.19999999999999996}); self.assertIsNotNone(Rule06().evaluate(asset))
