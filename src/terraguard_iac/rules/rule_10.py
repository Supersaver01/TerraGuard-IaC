from terraguard_iac.rules.base import BaseRule


class Rule10(BaseRule):
    rule_id = "TERRAGUARD_IAC-010"
    title = 'Review Metadata v1 control'
    severity = 'high'
    field = 'metadata_v1'
    operator = 'truthy'
    expected = 'Legacy instance metadata protocol is enabled'
    description = 'Detects risky value for metadata_v1'
    remediation = 'Require the hardened metadata service protocol.'
