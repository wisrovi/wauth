### Tweet 1/3
Storing API keys in plaintext .env files exposes secrets on disk, while spinning up a multi-node KMS for local Python tools or AI agents is overkill.

wauth (v0.5.0 LTS, MIT) encrypts vaults with machine-locked Fernet keys. 🧵

### Tweet 2/3
from wauth import WAuth

auth = WAuth()
auth.set("API_KEY", "secret-value")

if auth.valid("API_KEY", "secret-value"):
    print(auth.get("API_KEY"))

LocalDriver SQLite + Docker /run/secrets, rotate_key(), 138/138 pytest & 0 Bandit med/high.

### Tweet 3/3
Vaults are host-bound to the machine ID (cross-host moves use encrypted backup/restore).

pip install wauth

How do you protect local Python secrets without .env?
https://github.com/wisrovi/wauth

#Python #Security #WisroviSuite
