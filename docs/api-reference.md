# API Reference

The optional local HTTP service exposes `GET /health` and `POST /scan`. The scan endpoint accepts a JSON array of normalized assets and returns JSON findings. It binds to loopback by default. Do not expose it to untrusted networks without authentication, request limits and TLS termination.
