from dataclasses import dataclass, field
from typing import Any
from terraguard_iac.errors import InputValidationError

@dataclass(slots=True)
class Asset:
    id: str
    type: str
    name: str
    attributes: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, item):
        if not isinstance(item, dict): raise InputValidationError("each asset must be an object")
        required = ("id", "type", "name")
        if any(not isinstance(item.get(k), str) or not item[k].strip() for k in required):
            raise InputValidationError("asset requires non-empty string id, type and name")
        attrs = item.get("attributes", {})
        if not isinstance(attrs, dict): raise InputValidationError("asset attributes must be an object")
        return cls(item["id"], item["type"], item["name"], attrs)
