from html import escape

def render_html(result):
    rows = []
    for f in result.findings:
        rows.append("<tr>" + "".join(f"<td>{escape(str(v))}</td>" for v in (f.severity, f.rule_id, f.asset_name, f.title, f.remediation)) + "</tr>")
    return "<!doctype html><html><head><meta charset='utf-8'><title>Security Report</title></head><body><h1>Security Assessment</h1><p>Assets: " + str(result.scanned_assets) + " | Findings: " + str(len(result.findings)) + "</p><table><thead><tr><th>Severity</th><th>Rule</th><th>Asset</th><th>Finding</th><th>Remediation</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table></body></html>"
