def compare_with_baseline(findings, baseline):
    known = {(item.get("rule_id"), item.get("asset_id")) for item in baseline}
    return [item for item in findings if (item.rule_id, item.asset_id) not in known]
