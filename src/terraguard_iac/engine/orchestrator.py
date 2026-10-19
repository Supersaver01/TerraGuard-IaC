from terraguard_iac.models.asset import Asset
from terraguard_iac.models.scan import ScanResult
from terraguard_iac.engine.evaluator import Evaluator
from terraguard_iac.engine.normalizer import normalize_inventory
from terraguard_iac.engine.dedupe import deduplicate

class Scanner:
    def __init__(self, evaluator=None): self.evaluator = evaluator or Evaluator()
    def scan(self, raw_assets):
        normalized = normalize_inventory(raw_assets)
        assets = [Asset.from_dict(item) for item in normalized]
        findings = []
        for asset in assets: findings.extend(self.evaluator.evaluate(asset))
        return ScanResult(scanned_assets=len(assets), findings=deduplicate(findings))
