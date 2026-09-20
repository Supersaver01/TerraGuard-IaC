from dataclasses import dataclass, asdict
from terraguard_iac.engine.risk import score_severity

@dataclass(slots=True)
class Finding:
    rule_id: str
    severity: str
    title: str
    description: str
    asset_id: str
    asset_name: str
    evidence: str
    remediation: str

    @property
    def severity_score(self): return score_severity(self.severity)

    def to_dict(self):
        data = asdict(self); data["severity_score"] = self.severity_score; return data
