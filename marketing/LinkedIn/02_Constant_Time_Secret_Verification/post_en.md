Constant-Time Secret Verification Without Exposing Values in Python with WAuth

Calling get() and comparing secrets with == in application code exposes plaintext credentials in memory and opens subtle timing side-channels.

In wauth (v0.5.0 LTS, MIT, Python >=3.9, 4 core dependencies), auth.valid() and auth.async_valid() verify a candidate token against the encrypted vault using hmac.compare_digest inside LocalDriver.valid_secret() without ever returning the decrypted secret to caller scope.

Key verified capabilities:
- Zero-exposure verification: WAuth.valid(key, value_to_check) keeps the decrypted secret inside the driver boundary instead of returning plaintext to your endpoint.
- Constant-time comparison: LocalDriver.valid_secret() uses hmac.compare_digest() to mitigate timing attacks alongside async_valid() for FastAPI/asyncio services.
- Audited security posture: Direct PYTHONPATH=. pytest -q --tb=no passes 138 tests in 4.19s, paired with documented Pylint >= 9.5, 98% coverage, and 0 medium/high Bandit findings in SECURITY.md.

Install & run:
pip install wauth

from wauth import WAuth

auth = WAuth()
auth.set("WEBHOOK_TOKEN", "s3cr3t-value")

is_ok = auth.valid("WEBHOOK_TOKEN", "s3cr3t-value")
print("Verified without exposing plaintext:", is_ok)

Honest boundaries: valid() is an instance method on WAuth (not a module-level wauth.valid() function), and local vaults are bound to the host machine ID where created (cross-host migration uses encrypted backup/restore).

Do your Python services still pull secrets into memory just to check equality?

https://github.com/wisrovi/wauth

#Python #Security #DevSecOps #OpenSource #WisroviSuite
