---
title: "Stop storing API keys in plaintext .env files: machine-locked Fernet encryption with WAuth"
published: false
tags:
  - python
  - security
  - devsecops
  - opensource
---

Leaving API keys and `.pem` files in plaintext `.env` files exposes secrets on disk, while spinning up a multi-node KMS daemon for local services, AI agents, or CLI tools is often overkill.

## The Solution (`wauth` v0.5.0 LTS, MIT)

`wauth` (Python `>=3.9`, 4 runtime deps: `cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`) encrypts secrets with Fernet using a 32-byte key derived from SHA-256 of the salted machine ID, persisted in SQLite via `wsqlite`.

### Install

```bash
pip install wauth
```

### Runnable Example

```python
from wauth import WAuth

auth = WAuth()
auth.set("API_KEY", "secret-value")

if auth.valid("API_KEY", "secret-value"):
    value = auth.get("API_KEY")
    print("Verified secret:", value)
```

For in-memory `dict`/`list` payloads, `auth.encrypt()` and `auth.decrypt()` on a `WAuth` instance provide auto-JSON serialization (while module-level `wauth.encrypt`/`decrypt` accept `str` or `bytes`).

## 4 Architectural Differentiators

1. **Dual-Driver Factory (`LocalDriver` & `/run/secrets`):** Switches between encrypted local SQLite vaults and Docker Swarm/Compose `/run/secrets` automatically.
2. **Full lifecycle & async API:** Built-in `rotate_key()`, per-secret TTL expiration, encrypted `backup`/`restore` snapshots, `valid()`/`async_valid()`, and `async_set`/`async_get`.
3. **Audited & tested (`138 passed in 4.19s`):** Direct `PYTHONPATH=. pytest -q --tb=no` passes all 138 tests, paired with documented `Pylint >= 9.5`, `98%` coverage, and `0` medium/high Bandit findings in `SECURITY.md`.
4. **Honest machine-locked scope:** Vaults are bound to the host machine ID where created; cross-host migration requires encrypted `backup`/`restore` rather than multi-node KMS replication.

Are your local Python services and AI agents still reading API keys from plaintext `.env` files?

**Repository (MIT, 23 example suites):** https://github.com/wisrovi/wauth
