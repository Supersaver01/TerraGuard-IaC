from terraguard_iac.errors import InputValidationError
from terraguard_iac.constants import DEFAULT_MAX_ASSETS

def normalize_inventory(raw):
    if not isinstance(raw, list): raise InputValidationError("inventory must be a JSON array")
    if len(raw) > DEFAULT_MAX_ASSETS: raise InputValidationError("inventory exceeds asset limit")
    seen = set(); result = []
    for item in raw:
        if not isinstance(item, dict): raise InputValidationError("asset entries must be objects")
        ident = item.get("id")
        if ident in seen: raise InputValidationError(f"duplicate asset id: {ident}")
        seen.add(ident); result.append(item)
    return result
