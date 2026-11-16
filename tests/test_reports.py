import unittest
from terraguard_iac.engine.orchestrator import Scanner
from terraguard_iac.reports.html_report import render_html
class TestReports(unittest.TestCase):
    def test_html_output(self): self.assertIn("Security Assessment", render_html(Scanner().scan([])))
