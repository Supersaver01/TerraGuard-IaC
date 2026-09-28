from terraguard_iac.rules.base import BaseRule


class Rule06(BaseRule):
    rule_id = "TERRAGUARD_IAC-006"
    title = 'Review Tls version control'
    severity = 'medium'
    field = 'tls_version'
    operator = 'lt'
    expected = 1.2
    description = 'Detects risky value for tls_version'
    remediation = 'Require TLS 1.2 or newer for service endpoints.'
