from terraguard_iac.rules.base import BaseRule


class Rule07(BaseRule):
    rule_id = "TERRAGUARD_IAC-007"
    title = 'Review Public ip control'
    severity = 'medium'
    field = 'public_ip'
    operator = 'truthy'
    expected = 'Workload has an unnecessary public IP address'
    description = 'Detects risky value for public_ip'
    remediation = 'Use private networking and controlled ingress gateways.'
