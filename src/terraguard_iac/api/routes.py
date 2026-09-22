from terraguard_iac.engine.orchestrator import Scanner
from terraguard_iac.reports.json_report import render_json

def health(): return {"status": "ok"}
def scan(payload): return render_json(Scanner().scan(payload))
