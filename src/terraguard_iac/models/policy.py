from dataclasses import dataclass

@dataclass(frozen=True)
class Policy:
    name: str = "baseline"
    minimum_severity: str = "info"
    fail_on_critical: bool = True
