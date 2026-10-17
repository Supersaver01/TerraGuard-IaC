from terraguard_iac.rules.base import BaseRule


class Rule08(BaseRule):
    rule_id = "TERRAGUARD_IAC-008"
    title = 'Review Versioning control'
    severity = 'medium'
    field = 'versioning'
    operator = 'falsey'
    expected = 'Object versioning or recovery history is disabled'
    description = 'Detects risky value for versioning'
    remediation = 'Enable versioning where recovery requirements justify it.'
