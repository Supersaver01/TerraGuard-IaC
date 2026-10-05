import unittest
from terraguard_iac.cli import build_parser
class TestCLI(unittest.TestCase):
    def test_scan_arguments(self):
        args = build_parser().parse_args(["scan", "--input", "x.json"]); self.assertEqual(args.command, "scan")
