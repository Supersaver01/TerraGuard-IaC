from .base import InventoryConnector

class AZUREMockConnector(InventoryConnector):
    """Synthetic connector for tests; it never authenticates to a provider."""
    def __init__(self, assets=None): self.assets = list(assets or [])
    def fetch_assets(self): return list(self.assets)
