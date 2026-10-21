from dataclasses import dataclass
from typing import Any

@dataclass(slots=True)
class Report:
    title: str
    summary: dict[str, Any]
    findings: list[dict[str, Any]]
