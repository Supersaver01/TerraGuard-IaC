from terraguard_iac.rules.base import BaseRule


class Rule01(BaseRule):
    rule_id = "TERRAGUARD_IAC-001"
    title = 'Review S3 public control'
    severity = 'critical'
    field = 's3_public'
    operator = 'truthy'
    expected = 'Object storage bucket is publicly accessible'
    description = 'Detects risky value for s3_public'
    remediation = 'Block public access and validate bucket policy conditions.'
