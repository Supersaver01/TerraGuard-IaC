from terraguard_iac.rules.registry import load_rules

class Evaluator:
    def __init__(self, rules=None): self.rules = list(rules if rules is not None else load_rules())
    def evaluate(self, asset):
        findings = []
        for rule in self.rules:
            finding = rule.evaluate(asset)
            if finding is not None: findings.append(finding)
        return findings
