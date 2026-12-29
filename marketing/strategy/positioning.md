# Positioning — WAuth
- **Problema:** Guardar secretos en `.env` en texto plano expone credenciales y claves `.pem`, mientras desplegar HashiCorp Vault es excesivo para servicios embebidos, CLIs y edge nodes.
- **Solución:** `wauth` (`v0.5.0 LTS`, MIT) cifra secretos con Fernet + clave derivada por máquina en SQLite (`wsqlite`) y soporta Docker `/run/secrets`, rotación `rotate_key()`, TTL, snapshots y API async.
- **Límite honesto:** Al ser machine-locked, no sustituye a un KMS multi-región como HashiCorp Vault; está diseñado para nodos locales, contenedores y pipelines autónomos.
