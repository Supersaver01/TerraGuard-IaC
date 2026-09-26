"""Generate a minimal local inventory of Python package metadata."""
import json, sys
from pathlib import Path

def main():
    payload = {"bomFormat": "CycloneDX", "specVersion": "1.5", "version": 1, "components": []}
    Path(sys.argv[1] if len(sys.argv)>1 else "sbom-skeleton.json").write_text(json.dumps(payload, indent=2))
if __name__ == "__main__": main()
