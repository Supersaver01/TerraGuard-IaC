# CLI Guide

```bash
python -m terraguard_iac --help
python -m terraguard_iac scan --input examples/sample_assets.json
python -m terraguard_iac scan --input examples/sample_assets.json --format markdown
python -m terraguard_iac scan --input examples/sample_assets.json --output reports/out.json
```

Exit code is `0` for a completed scan and `2` for invalid input or runtime errors. Findings do not automatically fail the command; CI policy gates should be explicitly configured for the consuming environment.
