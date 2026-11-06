import re

_PATTERNS = [re.compile(r"(?i)(api[_-]?key|token|password|secret)(\s*[:=]\s*)[^\s,;]+"), re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")]

def redact_secrets(value):
    text = str(value)
    text = _PATTERNS[0].sub(r"\1\2[REDACTED]", text)
    return _PATTERNS[1].sub("[REDACTED_EMAIL]", text)
