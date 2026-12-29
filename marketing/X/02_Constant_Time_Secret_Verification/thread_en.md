### Tweet 1/3
Most Python services verify API tokens in two steps: fetch plaintext with get() into memory and compare with ==. That leaves secrets in RAM/logs and leaks timing side-channels.

### Tweet 2/3
wauth (v0.5.0 LTS, MIT, Python >=3.9) keeps verification inside the encrypted driver: WAuth.valid() / async_valid() return only a bool via hmac.compare_digest() (138 tests in 4.19s, 98% cov, 0 Bandit med/high).

### Tweet 3/3
valid() and async_valid() are instance methods on WAuth, and vaults are host-bound (use encrypted backup/restore across hosts). Do your endpoints still check secrets with ==?

pip install wauth
https://github.com/wisrovi/wauth

#Python #Security #OpenSource
