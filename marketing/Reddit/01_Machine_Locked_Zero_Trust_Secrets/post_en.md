**Title:** [P] Machine-locked Fernet secrets vault for Python services instead of plaintext .env files (wauth v0.5.0 LTS, MIT)

Leaving API keys and `.pem` credentials in plaintext `.env` files exposes secrets on disk, while deploying a multi-node KMS daemon for local services, CLI tools, or AI agents is often overkill.

I built `wauth` (`v0.5.0` LTS, MIT, Python `>=3.9`, 4 core dependencies: `cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`) to encrypt secrets with Fernet using a 32-byte key derived via SHA-256 from the salted machine ID, persisted in SQLite via `wsqlite`.

**Three architectural details:**
1. **Dual-Driver Factory (`LocalDriver` & `/run/secrets`):** Switches seamlessly between encrypted local SQLite vaults and Docker Swarm/Compose `/run/secrets`.
2. **Lifecycle & async API:** Supports `rotate_key()`, per-secret TTL expiration, encrypted `backup`/`restore` snapshots, `valid()`/`async_valid()`, and `async_set`/`async_get`.
3. **Audited & tested (`138 passed in 4.19s`):** Direct `PYTHONPATH=. pytest -q --tb=no` passes all 138 tests, alongside documented `Pylint >= 9.5`, `98%` coverage, and `0` medium/high Bandit findings in `SECURITY.md`.

```python
from wauth import WAuth

auth = WAuth()
auth.set("API_KEY", "secret-value")

if auth.valid("API_KEY", "secret-value"):
    print("Verified:", auth.get("API_KEY"))
```

For in-memory `dict`/`list` payloads, `auth.encrypt()` and `auth.decrypt()` on a `WAuth` instance provide auto-JSON serialization (whereas module-level `wauth.encrypt`/`decrypt` accept `str` or `bytes`).

**Honest limitations:**
- Vaults are cryptographically bound to the host machine ID where created; migrating across machines requires encrypted `backup`/`restore` rather than multi-node KMS replication.

How are you managing secrets for local Python services and AI agents without plaintext `.env` files?

Repo (MIT, 23 example suites): https://github.com/wisrovi/wauth
