**Versión en español (primer comentario del autor):**

Hola comunidad. Dejo también el resumen en español por si resulta útil al equipo.

La mayoría de servicios en Python verifican tokens o secretos de webhook en dos pasos: leen el secreto en memoria con `get()` y lo comparan en la aplicación con `==`. Eso deja credenciales en texto plano en RAM/logs y expone canales laterales de temporización.

Construí `wauth` (`v0.5.0` LTS, MIT, Python `>=3.9`, 4 dependencias core: `cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`) para mover la verificación dentro del driver cifrado:

1. **Cero exposición (`wauth/__init__.py#L231, L392`):** `WAuth.valid(key, value)` y `WAuth.async_valid(key, value)` devuelven solo un booleano sin sacar el texto plano del driver.
2. **Tiempo constante (`wauth/drivers/local.py#L148-L171`):** `LocalDriver.valid_secret()` descifra con la clave SHA-256 ligada al machine ID con salt y compara mediante `hmac.compare_digest()`.
3. **Línea base auditada (`SECURITY.md`):** `138` tests pasan en `4.19s`, con `Pylint >= 9.5`, `98%` de cobertura y `0` hallazgos medios/altos en Bandit.

Instalación: `pip install wauth`

Límites honestos: `valid()` y `async_valid()` son métodos de instancia `WAuth` (no existen a nivel de módulo), y las bóvedas SQLite locales están ligadas al host (usa `backup`/`restore` cifrados para migrar entre máquinas).

¿Vuestros endpoints siguen trayendo secretos a memoria solo para compararlos con `==`?

Repo (MIT, `SECURITY.md`, 23 suites): https://github.com/wisrovi/wauth
