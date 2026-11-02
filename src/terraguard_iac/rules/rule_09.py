from terraguard_iac.rules.base import BaseRule


class Rule09(BaseRule):
    rule_id = "TERRAGUARD_IAC-009"
    title = 'Review Kms missing control'
    severity = 'medium'
    field = 'kms_missing'
    operator = 'truthy'
    expected = 'Approved key-management configuration is missing'
    description = 'Detects risky value for kms_missing'
    remediation = 'Use an approved key-management service and rotation policy.'
