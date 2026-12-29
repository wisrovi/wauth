# Constant-Time Secret Verification Without Exposing Values in Python

## How WAuth.valid() and LocalDriver.valid_secret() eliminate plaintext credential exposure in caller memory and mitigate timing side-channels

Most Python services verify API tokens or webhook secrets with the same two-step pattern: fetch the secret string into memory with `get()`, then compare it in application code using `==`.

That convenience creates two subtle security gaps: plaintext secrets linger in application variables, logs, or tracebacks, and standard string `==` short-circuits on the first mismatched byte, leaking timing side-channels.

This article examines how **wauth** (`v0.5.0` LTS, MIT, Python `>=3.9`, 4 core dependencies: `cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`) solves zero-exposure verification in both sync and `asyncio` Python services.

---

## 1. Architectural Decisions: Driver-Boundary Verification

1. **Zero-exposure boundary (`wauth/__init__.py#L231, L392`):** `WAuth.valid(key, value_to_check)` and `WAuth.async_valid(key, value_to_check)` return only a boolean. The decrypted value never leaves the storage driver.
2. **Constant-time digest comparison (`wauth/drivers/local.py#L148-L171`):** Internally, `LocalDriver.valid_secret()` decrypts the stored Fernet token using the 32-byte key derived via SHA-256 from the salted machine ID and compares it against the candidate using `hmac.compare_digest(decrypted, value_to_check)`.
3. **Audited baseline:** Direct execution via `PYTHONPATH=. pytest -q --tb=no` passes all **138 tests in 4.19s**, paired with documented `Pylint >= 9.5`, `98%` coverage, and `0` medium/high Bandit findings in `SECURITY.md`.

---

## 2. Implementation & Runnable Example

```bash
pip install wauth
```

```python
from wauth import WAuth

auth = WAuth()
auth.set("WEBHOOK_TOKEN", "s3cr3t-value")

is_ok = auth.valid("WEBHOOK_TOKEN", "s3cr3t-value")
print("Verified without exposing plaintext:", is_ok)
```

For FastAPI or `asyncio` handlers, `await auth.async_valid("WEBHOOK_TOKEN", candidate)` executes the same constant-time verification without blocking the event loop.

---

## 3. Honest Engineering Boundaries

- **Instance-method scope:** `valid()` and `async_valid()` are methods on a `WAuth` instance—there is no module-level `wauth.valid()` function.
- **Host-bound vault scope:** Local SQLite vaults are cryptographically bound to the machine ID where created; migrating secrets between hosts requires encrypted `backup`/`restore` snapshots rather than multi-node KMS replication.

---

## 4. Conclusions

Moving secret comparison inside the encrypted driver boundary with `hmac.compare_digest()` removes plaintext secrets from application scope while keeping verification ergonomic across sync and async Python services.

Do your Python endpoints still pull secret values into memory just to check equality?

**Resources:**
- Source code, `SECURITY.md`, and 23 example suites (MIT): https://github.com/wisrovi/wauth
