from pathlib import Path

def ensure_directory(path):
    target = Path(path); target.mkdir(parents=True, exist_ok=True); return target
