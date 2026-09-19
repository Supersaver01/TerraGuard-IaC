from abc import ABC, abstractmethod

class InventoryConnector(ABC):
    @abstractmethod
    def fetch_assets(self):
        """Return normalized asset dictionaries. Implementations should be read-only."""
        raise NotImplementedError
