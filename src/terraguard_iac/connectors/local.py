import json
from pathlib import Path
from .base import InventoryConnector

class LocalJsonConnector(InventoryConnector):
    def __init__(self, path): self.path = Path(path)
    def fetch_assets(self): return json.loads(self.path.read_text(encoding="utf-8"))
