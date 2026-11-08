from terraguard_iac.rules.base import BaseRule


class Rule12(BaseRule):
    rule_id = "TERRAGUARD_IAC-012"
    title = 'Review Deletion protection control'
    severity = 'medium'
    field = 'deletion_protection'
    operator = 'falsey'
    expected = 'Critical resource deletion protection is disabled'
    description = 'Detects risky value for deletion_protection'
    remediation = 'Enable deletion protection for stateful production resources.'
