class ScanCache:
    """Small in-memory cache; callers must avoid storing sensitive raw values."""
    def __init__(self): self._items = {}
    def get(self, key): return self._items.get(key)
    def set(self, key, value): self._items[key] = value
    def clear(self): self._items.clear()
