from dataclasses import dataclass, field
from datetime import datetime, timezone
from .finding import Finding

@dataclass(slots=True)
class ScanResult:
    scanned_assets: int
    findings: list[Finding] = field(default_factory=list)
    generated_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    def summary(self):
        counts = {"critical": 0, "high": 0, "medium": 0, "low": 0, "info": 0}
        for item in self.findings: counts[item.severity] = counts.get(item.severity, 0) + 1
        return {"scanned_assets": self.scanned_assets, "total_findings": len(self.findings), "by_severity": counts}
