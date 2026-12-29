# Repository Analysis — WAuth

## Executive Summary
`wauth` (`v0.5.0`, `__lts__ = True`, MIT, Python `>=3.9`) is a machine-locked encrypted secret management library using Fernet (`cryptography>=41.0.0`), SQLite persistence (`wsqlite>=0.1.0`), Pydantic v2 (`pydantic>=2.0.0`), and `loguru>=0.7.0`.

## Verified Quality & Capabilities
- **Test Suite:** `PYTHONPATH=. pytest -q --tb=no` executed cleanly with **138 passed in 4.19s** (`EV-WA-006`).
- **Dual Driver & Features:** Local SQLite vault + Docker Swarm/Compose `/run/secrets`, `rotate_key()`, TTL expiration, encrypted snapshots (`backup`/`restore`), `valid()`/`async_valid()`, and on-the-fly `encrypt()`/`decrypt()`.
- **Honest Scope:** Machine-derived SHA-256 key locks vaults to the host where created; migrating across hosts requires encrypted backup/restore rather than transparent multi-node KMS replication.
