# Verificación de Secretos en Tiempo Constante Sin Exponer Valores en Python

## Cómo WAuth.valid() y LocalDriver.valid_secret() eliminan la exposición de credenciales en texto plano en memoria y mitigan canales laterales de tiempo

La mayoría de servicios en Python verifican tokens de API o secretos de webhook con el mismo patrón de dos pasos: traen el secreto a memoria con `get()` y lo comparan en el código de la aplicación con `==`.

Esa comodidad introduce dos brechas sutiles de seguridad: los secretos en texto plano permanecen en variables, logs o tracebacks de la aplicación, y la comparación estándar `==` corta en el primer byte distinto, filtrando canales laterales de temporización.

Este artículo explica cómo **wauth** (`v0.5.0` LTS, licencia MIT, Python `>=3.9`, 4 dependencias core: `cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`) resuelve la verificación sin exposición tanto en servicios síncronos como `asyncio`.

---

## 1. Decisiones arquitectónicas: verificación dentro del driver

1. **Límite de cero exposición (`wauth/__init__.py#L231, L392`):** `WAuth.valid(key, value_to_check)` y `WAuth.async_valid(key, value_to_check)` devuelven únicamente un booleano. El valor descifrado nunca sale del driver de almacenamiento.
2. **Comparación en tiempo constante (`wauth/drivers/local.py#L148-L171`):** Internamente, `LocalDriver.valid_secret()` descifra el token Fernet guardado usando la clave de 32 bytes derivada mediante SHA-256 del ID de máquina con salt y lo compara contra el candidato usando `hmac.compare_digest(decrypted, value_to_check)`.
3. **Línea base auditada:** La ejecución directa `PYTHONPATH=. pytest -q --tb=no` pasa los **138 tests en 4.19s**, acompañada de `Pylint >= 9.5`, `98%` de cobertura y `0` hallazgos medios/altos de Bandit documentados en `SECURITY.md`.

---

## 2. Implementación y ejemplo ejecutable

```bash
pip install wauth
```

```python
from wauth import WAuth

auth = WAuth()
auth.set("WEBHOOK_TOKEN", "s3cr3t-value")

is_ok = auth.valid("WEBHOOK_TOKEN", "s3cr3t-value")
print("Verificado sin exponer texto plano:", is_ok)
```

En handlers FastAPI o `asyncio`, `await auth.async_valid("WEBHOOK_TOKEN", candidate)` ejecuta la misma verificación en tiempo constante sin bloquear el event loop.

---

## 3. Límites honestos de ingeniería

- **Alcance de método de instancia:** `valid()` y `async_valid()` son métodos de una instancia `WAuth`—no existe una función a nivel de módulo `wauth.valid()`.
- **Alcance ligado al host:** Las bóvedas SQLite locales están ligadas criptográficamente al ID de la máquina donde se crean; migrar secretos entre hosts requiere snapshots cifrados `backup`/`restore` en lugar de replicación KMS multinodo.

---

## 4. Conclusiones

Mover la comparación de secretos dentro del límite cifrado del driver con `hmac.compare_digest()` elimina secretos en texto plano del código de aplicación manteniendo una API ergonómica en Python sync y async.

¿Tus endpoints en Python siguen trayendo secretos a memoria solo para comprobar igualdad?

**Recursos:**
- Código fuente, `SECURITY.md` y 23 suites de ejemplos (MIT): https://github.com/wisrovi/wauth
