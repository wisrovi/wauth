Stop storing API keys and .pem files in plaintext .env files: machine-locked Fernet encryption with SQLite persistence

Leaving credentials in plaintext .env files exposes secrets on disk, while deploying a full multi-node KMS daemon for local services, CLIs, or edge containers is often overkill.

WAuth (v0.5.0 LTS, MIT, Python >=3.9) encrypts secrets with Fernet (via cryptography>=41.0.0) using a 32-byte key derived from SHA-256 of the salted machine ID, persisted in SQLite via wsqlite:

from wauth import WAuth

auth = WAuth()
auth.set("API_KEY", "secret-value")
ok = auth.valid("API_KEY", "secret-value")
value = auth.get("API_KEY")

Three verified capabilities out of the box:
1. 138 unit tests passing in 4.19s (pytest), plus Pylint >= 9.5, 98% coverage, and 0 medium/high Bandit findings documented in SECURITY.md.
2. Dual-driver Factory supporting local encrypted SQLite vaults and Docker Swarm/Compose /run/secrets, plus rotate_key(), TTL expiration, and encrypted backup/restore.
3. Full async workflow support (async_set, async_get, async_valid), on-the-fly encrypt()/decrypt(), and 23 example suites.

Honest architectural scope: because the vault key is machine-locked to the host where it was created, migrating secrets across servers requires encrypted backup/restore rather than transparent multi-node KMS replication.

Swipe through the 7-slide technical guide below for the Dual-Driver architecture and verified secret lifecycle.

Are your local Python services and AI agents still reading API keys from plaintext .env files?

Try it in 10s: pip install wauth
GitHub (MIT): https://github.com/wisrovi/wauth

#Python #CyberSecurity #DevSecOps #OpenSource #WisroviSuite
