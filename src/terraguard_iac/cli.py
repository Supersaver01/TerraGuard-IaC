import argparse
import json
import sys
from pathlib import Path
from terraguard_iac.engine.orchestrator import Scanner
from terraguard_iac.reports.json_report import render_json
from terraguard_iac.reports.markdown_report import render_markdown
from terraguard_iac.reports.html_report import render_html
from terraguard_iac.logging_config import configure_logging

def build_parser():
    parser = argparse.ArgumentParser(prog="terraguard-iac", description='Infrastructure-as-Code policy checks for Terraform and Kubernetes manifests')
    sub = parser.add_subparsers(dest="command")
    scan = sub.add_parser("scan", help="evaluate a local JSON asset inventory")
    scan.add_argument("--input", required=True, help="path to JSON inventory")
    scan.add_argument("--output", help="optional output file")
    scan.add_argument("--format", choices=["json", "markdown", "html"], default="json")
    scan.add_argument("--min-severity", choices=["info", "low", "medium", "high", "critical"], default="info")
    scan.add_argument("--verbose", action="store_true")
    return parser

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command != "scan":
        parser.print_help()
        return 0
    configure_logging("DEBUG" if args.verbose else "INFO")
    try:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        result = Scanner().scan(raw)
        result.findings = [f for f in result.findings if f.severity_score >= __import__("terraguard_iac.engine.risk", fromlist=["SEVERITY_SCORE"]).SEVERITY_SCORE[args.min_severity]]
        if args.format == "markdown": output = render_markdown(result)
        elif args.format == "html": output = render_html(result)
        else: output = render_json(result)
        if args.output:
            target = Path(args.output); target.parent.mkdir(parents=True, exist_ok=True); target.write_text(output, encoding="utf-8")
        else:
            print(output)
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
