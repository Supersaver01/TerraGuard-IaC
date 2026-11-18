# Contributing

1. Open an issue describing the security control or defect.
2. Add or update a deterministic test fixture.
3. Implement the smallest focused change.
4. Run `python -m unittest discover -s tests` and `ruff check .`.
5. Submit a pull request with expected behavior, evidence and compatibility notes.

Avoid adding live credentials, real personal data or unreviewed network scanning behavior.
