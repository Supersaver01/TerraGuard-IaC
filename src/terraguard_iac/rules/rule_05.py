from terraguard_iac.rules.base import BaseRule


class Rule05(BaseRule):
    rule_id = "TERRAGUARD_IAC-005"
    title = 'Review Logging control'
    severity = 'high'
    field = 'logging'
    operator = 'falsey'
    expected = 'Infrastructure audit logging is disabled'
    description = 'Detects risky value for logging'
    remediation = 'Enable control-plane and data-access logging.'
