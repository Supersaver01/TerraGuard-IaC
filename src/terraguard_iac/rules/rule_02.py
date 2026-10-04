from terraguard_iac.rules.base import BaseRule


class Rule02(BaseRule):
    rule_id = "TERRAGUARD_IAC-002"
    title = 'Review Encryption control'
    severity = 'high'
    field = 'encryption'
    operator = 'falsey'
    expected = 'Storage or database encryption is disabled'
    description = 'Detects risky value for encryption'
    remediation = 'Enable encryption at rest with an approved key policy.'
