from time import perf_counter
from pathlib import Path
import json
from terraguard_iac.engine.orchestrator import Scanner

data = json.loads(Path("examples/sample_assets.json").read_text())
start = perf_counter(); result = Scanner().scan(data); elapsed = perf_counter() - start
print({"assets": result.scanned_assets, "findings": len(result.findings), "elapsed_seconds": round(elapsed, 6)})
