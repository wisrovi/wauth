---
title: "Constant-Time Secret Verification Without Exposing Plaintext in Python with wauth"
published: false
tags:
  - python
  - security
  - devsecops
  - opensource
---

Most Python services verify API tokens or webhook secrets with the same two-step pattern: fetch the secret into application memory with `get()` and compare it in Python with `==`.

That convenience introduces two subtle security gaps: plaintext secrets linger in application variables, logs, or tracebacks, and standard `==` comparison short-circuits on the first mismatched byte, leaking timing side-channels.

## The Solution (`wauth` v0.5.0 LTS, MIT)

With Python `>=3.9` and 4 core dependencies (`cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`), `wauth` keeps verification inside the encrypted storage driver across both sync and `asyncio` services:

1. **Zero-exposure boundary (`wauth/__init__.py#L231, L392`):** `WAuth.valid(key, value_to_check)` and `WAuth.async_valid(key, value_to_check)` return only a boolean. The decrypted secret never leaves the storage driver.
2. **Constant-time comparison (`wauth/drivers/local.py#L148-L171`):** Internally, `LocalDriver.valid_secret()` decrypts the stored Fernet token using the 32-byte key derived via SHA-256 from the salted machine ID and checks the candidate with `hmac.compare_digest(decrypted, value_to_check)`.
3. **Audited baseline:** Running `PYTHONPATH=. pytest -q --tb=no` passes all **138 tests in 4.19s**, alongside `Pylint >= 9.5`, `98%` coverage, and `0` medium/high Bandit findings documented in `SECURITY.md`.

### Install

```bash
pip install wauth
```

### Runnable Example

```python
from wauth import WAuth

auth = WAuth()
auth.set("WEBHOOK_TOKEN", "s3cr3t-value")

is_ok = auth.valid("WEBHOOK_TOKEN", "s3cr3t-value")
print("Verified without exposing plaintext:", is_ok)
```

In FastAPI or `asyncio` handlers, `await auth.async_valid("WEBHOOK_TOKEN", candidate)` executes the same constant-time verification without blocking the event loop.

### Honest Boundaries

- **Instance-method scope:** `valid()` and `async_valid()` are methods on a `WAuth` instance—there is no module-level `wauth.valid()` function.
- **Host-bound scope:** Local SQLite vaults are cryptographically bound to the machine ID where they are created; migrating secrets between hosts requires encrypted `backup`/`restore` snapshots rather than multi-node KMS replication.

Do your Python endpoints still pull secrets into memory just to check equality?

**Repository (MIT, `SECURITY.md`, 23 example suites):** https://github.com/wisrovi/wauth
