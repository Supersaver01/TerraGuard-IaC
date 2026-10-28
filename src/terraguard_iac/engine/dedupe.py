def deduplicate(findings):
    unique = {}
    for finding in findings:
        key = (finding.rule_id, finding.asset_id)
        unique.setdefault(key, finding)
    return sorted(unique.values(), key=lambda f: (-f.severity_score, f.asset_id, f.rule_id))
