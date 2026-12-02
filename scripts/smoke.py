from terraguard_iac.engine.orchestrator import Scanner
from pathlib import Path
import json

if __name__ == "__main__":
    data = json.loads(Path("examples/sample_assets.json").read_text())
    result = Scanner().scan(data)
    print(result.summary())
