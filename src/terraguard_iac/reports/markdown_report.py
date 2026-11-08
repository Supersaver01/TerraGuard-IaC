def render_markdown(result):
    lines = ["# Security Assessment Report", "", f"Generated: {result.generated_at}", "", f"Assets scanned: {result.scanned_assets}", f"Findings: {len(result.findings)}", "", "| Severity | Rule | Asset | Finding |", "|---|---|---|---|"]
    for f in result.findings:
        safe = f.title.replace("|", "\\|")
        lines.append(f"| {f.severity} | {f.rule_id} | {f.asset_name} | {safe} |")
    return "\n".join(lines) + "\n"
