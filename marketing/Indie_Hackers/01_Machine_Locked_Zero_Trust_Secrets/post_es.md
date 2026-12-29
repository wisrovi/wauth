# Por qué reemplacé archivos .env en texto plano con bóvedas Fernet ligadas a la máquina en Python

Al lanzar servicios locales en Python, herramientas CLI o agentes de IA, guardar claves de API y credenciales `.pem` en archivos `.env` en texto plano suele ser el atajo por defecto—hasta que un backup, una captura o un repo compartido las expone.

Por otro lado, desplegar y operar un clúster KMS multinodo solo para proteger secretos locales en una sola máquina resulta excesivo.

Para resolver esa fricción, construí `wauth` (`v0.5.0` LTS, licencia MIT, Python `>=3.9`, 4 dependencias core: `cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`) para cifrar secretos con Fernet usando una clave de 32 bytes derivada mediante SHA-256 del ID de máquina con salt, persistida en SQLite vía `wsqlite`:

```bash
pip install wauth
```

```python
from wauth import WAuth

auth = WAuth()
auth.set("API_KEY", "secret-value")

if auth.valid("API_KEY", "secret-value"):
    print("Verificado:", auth.get("API_KEY"))
```

Para payloads en memoria `dict`/`list`, los métodos `auth.encrypt()` y `auth.decrypt()` en una instancia `WAuth` ofrecen serialización JSON automática (mientras que las funciones a nivel de módulo `wauth.encrypt`/`decrypt` aceptan `str` o `bytes`).

**Lo que funcionó limpio para equipos pequeños:**
- **Factory Dual-Driver (`LocalDriver` y `/run/secrets`):** Cambia automáticamente entre bóvedas SQLite cifradas en local y `/run/secrets` en Docker Swarm/Compose.
- **Ciclo de vida completo y API asíncrona:** Incluye `rotate_key()`, expiración TTL por secreto, snapshots cifrados `backup`/`restore`, `valid()`/`async_valid()` y `async_set`/`async_get`.
- **Auditada y probada (`138 passed in 4.19s`):** La ejecución directa `PYTHONPATH=. pytest -q --tb=no` pasa los 138 tests, junto con `Pylint >= 9.5`, `98%` de cobertura y `0` hallazgos medios/altos de Bandit documentados en `SECURITY.md`.

**El trade-off honesto:** Las bóvedas están ligadas criptográficamente al ID de la máquina donde se crean; migrar secretos entre máquinas requiere usar `backup`/`restore` cifrados en lugar de replicación KMS multinodo.

¿Cómo proteges tus API keys en servicios locales en Python o agentes de IA sin dejar archivos `.env` en texto plano?

https://github.com/wisrovi/wauth
