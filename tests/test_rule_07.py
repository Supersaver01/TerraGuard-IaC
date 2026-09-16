import unittest
from terraguard_iac.models.asset import Asset
from terraguard_iac.rules.rule_07 import Rule07
class TestRule07(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'public_ip': True}); self.assertIsNotNone(Rule07().evaluate(asset))
