Versión en español para la comunidad hispanohablante (autor: Wisrovi / u/wisrovirodriguez):

Guardar claves de API y archivos `.pem` en archivos `.env` en texto plano expone secretos en disco, mientras que desplegar un KMS multinodo para servicios locales, herramientas CLI o agentes de IA suele ser excesivo.

Construí `wauth` (`v0.5.0` LTS, licencia MIT, Python `>=3.9`, 4 dependencias core: `cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`) para cifrar secretos con Fernet usando una clave de 32 bytes derivada mediante SHA-256 del ID de máquina con salt, persistida en SQLite vía `wsqlite`.

**Tres detalles arquitectónicos clave:**
1. **Factory Dual-Driver (`LocalDriver` y `/run/secrets`):** Cambia sin fricción entre bóvedas SQLite cifradas en local y `/run/secrets` en Docker Swarm/Compose.
2. **Ciclo de vida y API asíncrona:** Soporta `rotate_key()`, expiración TTL por secreto, snapshots cifrados `backup`/`restore`, `valid()`/`async_valid()` y `async_set`/`async_get`.
3. **Auditada y probada (`138 passed in 4.19s`):** La ejecución directa `PYTHONPATH=. pytest -q --tb=no` pasa los 138 tests, acompañada de `Pylint >= 9.5`, `98%` de cobertura y `0` hallazgos medios/altos de Bandit documentados en `SECURITY.md`.

```python
from wauth import WAuth

auth = WAuth()
auth.set("API_KEY", "secret-value")

if auth.valid("API_KEY", "secret-value"):
    print("Verificado:", auth.get("API_KEY"))
```

Para payloads en memoria `dict`/`list`, los métodos `auth.encrypt()` y `auth.decrypt()` de una instancia `WAuth` añaden serialización JSON automática (mientras que `wauth.encrypt`/`decrypt` a nivel de módulo aceptan `str` o `bytes`).

**Limitaciones honestas:**
- La bóveda está ligada criptográficamente al ID del host donde se crea; migrar entre máquinas requiere usar `backup`/`restore` cifrados en lugar de replicación KMS multinodo.

¿Cómo gestionas secretos en servicios locales en Python o agentes de IA sin dejar archivos `.env` en texto plano?

Repo (MIT, 23 suites de ejemplos): https://github.com/wisrovi/wauth
