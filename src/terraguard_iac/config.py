from dataclasses import dataclass
from pathlib import Path
import tomllib

@dataclass(frozen=True)
class AppConfig:
    log_level: str = "INFO"
    report_dir: str = "reports"
    max_input_bytes: int = 5_000_000

def load_config(path=None):
    if path is None:
        return AppConfig()
    data = tomllib.loads(Path(path).read_text(encoding="utf-8"))
    app = data.get("app", {})
    return AppConfig(log_level=str(app.get("log_level", "INFO")), report_dir=str(app.get("report_dir", "reports")), max_input_bytes=int(app.get("max_input_bytes", 5_000_000)))
