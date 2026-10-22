def validate_scan_payload(payload):
    if not isinstance(payload, list): raise ValueError("payload must be a JSON array")
    if len(payload) > 10000: raise ValueError("payload too large")
    return payload
