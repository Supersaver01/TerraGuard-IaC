# Threat Model

## Assets

- Inventory records and configuration files
- Findings, evidence and generated reports
- Operator environment and CI workflow

## Threats

- Malformed input causing parser or resource exhaustion
- Sensitive values copied into logs or reports
- False positives or stale inventory creating incorrect remediation
- Unauthorized use against systems outside the operator's scope

## Mitigations

Validate input, redact likely secrets, keep connectors read-only, bound file sizes, escape HTML output, use least-privilege execution and require human verification before remediation.
