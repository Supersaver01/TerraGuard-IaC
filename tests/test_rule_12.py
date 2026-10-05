import unittest
from terraguard_iac.models.asset import Asset
from terraguard_iac.rules.rule_12 import Rule12
class TestRule12(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'deletion_protection': False}); self.assertIsNotNone(Rule12().evaluate(asset))
