from terraguard_iac.rules.base import BaseRule


class Rule11(BaseRule):
    rule_id = "TERRAGUARD_IAC-011"
    title = 'Review Backup control'
    severity = 'high'
    field = 'backup'
    operator = 'falsey'
    expected = 'Backup policy is absent'
    description = 'Detects risky value for backup'
    remediation = 'Define automated backups and periodically test restoration.'
