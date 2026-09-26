import unittest
from terraguard_iac.engine.orchestrator import Scanner
class TestEndToEnd(unittest.TestCase):
    def test_sample_rule_detects(self):
        data=[{"id":"x","type":"demo","name":"demo","attributes":{'s3_public': True}}]
        self.assertGreaterEqual(len(Scanner().scan(data).findings),1)
