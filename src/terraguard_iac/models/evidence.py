from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Evidence:
    field: str
    observed_value: str
    source: str = "inventory"
