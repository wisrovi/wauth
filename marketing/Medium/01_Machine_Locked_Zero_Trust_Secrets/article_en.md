# Stop Storing API Keys in Plaintext `.env` Files: Machine-Locked Fernet Encryption with WAuth

## How `wauth` v0.5.0 LTS combines Fernet encryption, SHA-256 machine-ID key derivation, SQLite persistence (`wsqlite`), and a Dual-Driver Docker `/run/secrets` factory

In local Python services, AI agents, and CLI tools, teams routinely fall into one of two extremes: leaving API keys and `.pem` files in plaintext `.env` files on disk, or deploying a multi-node KMS daemon for a single-host workflow.

---

## 1. The Technical Problem

Plaintext `.env` configurations introduce three operational risks:

1. **Unencrypted secrets at rest:** Any backup, container layer, or local read exposes credentials in plaintext.
2. **Missing rotation & expiration:** Static environment variables offer no built-in key rotation (`rotate_key()`) or per-secret TTL expiration.
3. **Environment drift between dev and Docker:** Code written for local files often has to be rewritten when reading `/run/secrets` inside Docker Swarm or Compose.

---

## 2. Architectural Decisions

`wauth` (`v0.5.0`, `__lts__ = True`, MIT, Python `>=3.9`, built with `hatchling`) keeps **4 runtime dependencies** (`cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`) and organizes secret management around four decisions:

- **Fernet + SHA-256 machine-derived key:** `CryptoEngine` derives a 32-byte key from the salted machine ID and also supports on-the-fly `encrypt()` / `decrypt()` without database storage.
- **SQLite persistence via `wsqlite`:** `SecretModel` and `Vault` validate records with Pydantic v2 and store encrypted entries in local SQLite.
- **Dual-Driver Factory:** Automatically switches between `LocalDriver` (encrypted SQLite vault) and Docker `/run/secrets` based on runtime environment.
- **Full lifecycle & async API:** Supports `rotate_key()`, TTL expiration, encrypted `backup`/`restore` snapshots, `valid()` / `async_valid()` verification without exposing values, and `async_set` / `async_get` / `async_delete`.

---

## 3. Implementation & Real Code

Install the package:

```bash
pip install wauth
```

Here is a complete example verified against `wauth` (`v0.5.0 LTS`):

```python
from wauth import WAuth

auth = WAuth()
auth.set("API_KEY", "secret-value")

if auth.valid("API_KEY", "secret-value"):
    value = auth.get("API_KEY")
    print("Verified secret:", value)
```

For temporary in-memory payloads, `auth.encrypt()` and `auth.decrypt()` on a `WAuth` instance protect dicts and lists directly via auto-JSON serialization (whereas module-level `wauth.encrypt`/`decrypt` accept `str` or `bytes`).

---

## 4. Trade-offs & Honest Scope Boundaries

- **Machine-locked host scope:** Because the encryption key is derived from the local machine ID, vaults are tied to the host where they were created. Migrating secrets across servers requires encrypted `backup`/`restore` snapshots rather than transparent multi-node KMS replication.
- **Not a multi-region KMS:** If your architecture requires centralized multi-region secret distribution across dozens of hosts, pair containers with `/run/secrets` or use an external KMS.

---

## 5. Verification & Observed Results

- **Direct test execution (`PYTHONPATH=. pytest -q --tb=no`):** **138 passed in 4.19s** (`0` failures across 8 test files in `test/`).
- **Documented quality & security (`README.md` & `SECURITY.md`):** **Pylint ≥ 9.5**, **98% test coverage**, and **Bandit scan with 0 medium/high findings**.
- **23 example suites:** Reproducible examples from `examples/00 base` and `examples/08 Docker secrets` through `examples/22 encript - decript`.

---

## 6. Conclusions

If your Python services, CI/CD scripts, or local AI agents still rely on plaintext `.env` files, `wauth` provides Fernet encryption, SQLite persistence, key rotation, and Docker `/run/secrets` parity in 4 dependencies.

Are your local Python services and AI agents still reading API keys from plaintext `.env` files?

---

## Resources

- **GitHub Repository (MIT, 23 example suites):** https://github.com/wisrovi/wauth
