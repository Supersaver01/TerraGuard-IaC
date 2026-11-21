from terraguard_iac.rules.base import BaseRule


class Rule03(BaseRule):
    rule_id = "TERRAGUARD_IAC-003"
    title = 'Review Security group open control'
    severity = 'critical'
    field = 'security_group_open'
    operator = 'truthy'
    expected = 'Network rule allows broad inbound access'
    description = 'Detects risky value for security_group_open'
    remediation = 'Restrict source ranges and expose only required ports.'
