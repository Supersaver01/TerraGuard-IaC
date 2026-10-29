SEVERITY_SCORE = {"info": 0, "low": 1, "medium": 2, "high": 3, "critical": 4}

def score_severity(value):
    try: return SEVERITY_SCORE[value.lower()]
    except (AttributeError, KeyError): return 0

def risk_label(findings):
    return max((f.severity for f in findings), key=score_severity, default="info")
