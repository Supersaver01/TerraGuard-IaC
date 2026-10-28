import json

def render_json(result):
    payload = {"generated_at": result.generated_at, "summary": result.summary(), "findings": [f.to_dict() for f in result.findings]}
    return json.dumps(payload, indent=2, ensure_ascii=False)
