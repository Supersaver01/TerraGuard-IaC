import unittest
from terraguard_iac.config import load_config
class TestConfig(unittest.TestCase):
    def test_defaults(self): self.assertEqual(load_config().log_level, "INFO")
