import unittest
from terraguard_iac.models.asset import Asset
class TestModels(unittest.TestCase):
    def test_asset_parse(self): self.assertEqual(Asset.from_dict({"id":"1","type":"demo","name":"asset"}).id, "1")
