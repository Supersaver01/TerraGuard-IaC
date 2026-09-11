from terraguard_iac.rules.base import BaseRule


class Rule04(BaseRule):
    rule_id = "TERRAGUARD_IAC-004"
    title = 'Review Iam admin control'
    severity = 'critical'
    field = 'iam_admin'
    operator = 'truthy'
    expected = 'Infrastructure identity receives broad administrator access'
    description = 'Detects risky value for iam_admin'
    remediation = 'Apply least-privilege IAM roles and scoped resource permissions.'
