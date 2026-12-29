# Content Pillars — WAuth
1. Secretos machine-locked frente a `.env` en texto plano
2. Cifrado Fernet + SQLite (`wsqlite`) y Pydantic v2
3. Dual Driver: Bóveda local vs Docker `/run/secrets`
4. Rotación `rotate_key()`, TTL y Backup/Restore
5. Verificación segura con `valid()` / `async_valid()` y API async
6. Cifrado on-the-fly (`encrypt`/`decrypt`) y 138 tests en verde
