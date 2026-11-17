from terraguard_iac.models.finding import Finding

class BaseRule:
    rule_id = "BASE-000"
    title = "Base rule"
    severity = "low"
    field = ""
    operator = "missing"
    expected = None
    description = "Base policy rule"
    remediation = "Review the configuration."

    def matches(self, attributes):
        exists = self.field in attributes
        value = attributes.get(self.field)
        op = self.operator
        if op == "missing": return not exists
        if not exists: return False
        if op == "truthy": return bool(value)
        if op == "falsey": return not bool(value)
        if op == "eq": return value == self.expected
        if op == "gt":
            try: return float(value) > float(self.expected)
            except (TypeError, ValueError): return False
        if op == "lt":
            try: return float(value) < float(self.expected)
            except (TypeError, ValueError): return False
        if op == "contains": return str(self.expected).lower() in str(value).lower()
        return False

    def evaluate(self, asset):
        if not self.matches(asset.attributes): return None
        observed = "<missing>" if self.field not in asset.attributes else repr(asset.attributes.get(self.field))
        return Finding(self.rule_id, self.severity, self.title, self.description, asset.id, asset.name, f"{self.field}={observed}", self.remediation)
