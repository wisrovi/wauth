# Why I replaced plaintext .env files with machine-locked Fernet vaults in Python

When shipping local Python services, CLI tools, or AI agents, storing API keys and `.pem` credentials in plaintext `.env` files is the default shortcut—until a backup, screenshot, or shared repo leaks them.

On the other hand, deploying and operating a multi-node KMS cluster just to protect local secrets on a single machine is overkill.

To solve that friction, I built `wauth` (`v0.5.0` LTS, MIT, Python `>=3.9`, 4 core dependencies: `cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`) to encrypt secrets with Fernet using a 32-byte key derived via SHA-256 from the salted machine ID, persisted in SQLite via `wsqlite`:

```bash
pip install wauth
```

```python
from wauth import WAuth

auth = WAuth()
auth.set("API_KEY", "secret-value")

if auth.valid("API_KEY", "secret-value"):
    print("Verified:", auth.get("API_KEY"))
```

For in-memory `dict`/`list` payloads, `auth.encrypt()` and `auth.decrypt()` on a `WAuth` instance provide auto-JSON serialization (while module-level `wauth.encrypt`/`decrypt` accept `str` or `bytes`).

**What shipped cleanly for small teams:**
- **Dual-Driver Factory (`LocalDriver` & `/run/secrets`):** Switches between encrypted local SQLite vaults and Docker Swarm/Compose `/run/secrets` automatically.
- **Full lifecycle & async API:** Built-in `rotate_key()`, per-secret TTL expiration, encrypted `backup`/`restore` snapshots, `valid()`/`async_valid()`, and `async_set`/`async_get`.
- **Audited & tested (`138 passed in 4.19s`):** Direct `PYTHONPATH=. pytest -q --tb=no` passes all 138 tests, paired with documented `Pylint >= 9.5`, `98%` coverage, and `0` medium/high Bandit findings in `SECURITY.md`.

**The honest trade-off:** Vaults are cryptographically bound to the host machine ID where created; migrating secrets across machines requires encrypted `backup`/`restore` rather than multi-node KMS replication.

How are you protecting API keys in local Python services and AI agents without plaintext `.env` files?

https://github.com/wisrovi/wauth
