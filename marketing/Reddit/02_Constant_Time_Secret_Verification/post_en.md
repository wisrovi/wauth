**Title:** [P] Constant-time secret verification without exposing plaintext to app memory in Python (wauth v0.5.0 LTS, MIT)

Most Python services verify API tokens or webhook secrets with the same two-step pattern: fetch the secret into application memory with `get()` and compare it in Python with `==`.

That convenience leaves plaintext credentials in application variables, logs, or tracebacks, and standard `==` comparison short-circuits on the first mismatched byte, leaking timing side-channels.

I built `wauth` (`v0.5.0` LTS, MIT, Python `>=3.9`, 4 core dependencies: `cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`) so secret verification stays inside the encrypted storage driver across sync and `asyncio` services.

**Three architectural details:**
1. **Zero-exposure verification (`wauth/__init__.py#L231, L392`):** `WAuth.valid(key, value_to_check)` and `WAuth.async_valid(key, value_to_check)` return only a boolean; the decrypted secret never leaves the driver.
2. **Constant-time comparison (`wauth/drivers/local.py#L148-L171`):** `LocalDriver.valid_secret()` decrypts the Fernet token using the 32-byte key derived via SHA-256 from the salted machine ID and compares using `hmac.compare_digest(decrypted, value_to_check)`.
3. **Audited baseline (`SECURITY.md`):** Direct `PYTHONPATH=. pytest -q --tb=no` passes all 138 tests in 4.19s, alongside `Pylint >= 9.5`, `98%` coverage, and `0` medium/high Bandit findings.

```python
from wauth import WAuth

auth = WAuth()
auth.set("WEBHOOK_TOKEN", "s3cr3t-value")

print("Verified without exposing plaintext:", auth.valid("WEBHOOK_TOKEN", "s3cr3t-value"))
```

Install with `pip install wauth`.

**Honest limitations:**
- `valid()` and `async_valid()` are instance methods on `WAuth`—there is no module-level `wauth.valid()` function.
- Local SQLite vaults are cryptographically bound to the host machine ID where they are created; migrating secrets across hosts requires encrypted `backup`/`restore` snapshots rather than multi-node KMS replication.

Do your Python endpoints still pull secrets into memory just to check equality?

Repo (MIT, `SECURITY.md`, 23 example suites): https://github.com/wisrovi/wauth
