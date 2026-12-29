---
title: "Verificación de secretos en tiempo constante sin exponer texto plano en Python con wauth"
published: false
tags:
  - python
  - security
  - opensource
  - spanish
---

La mayoría de servicios en Python verifican tokens de API o secretos de webhook con el mismo patrón de dos pasos: leen el secreto en memoria con `get()` y lo comparan en la aplicación con `==`.

Esa comodidad introduce dos brechas sutiles de seguridad: los secretos en texto plano permanecen en variables, logs o tracebacks, y la comparación estándar `==` corta en el primer byte distinto, filtrando canales laterales de temporización.

## La solución (`wauth` v0.5.0 LTS, MIT)

Con Python `>=3.9` y 4 dependencias core (`cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`), `wauth` mantiene la verificación dentro del driver cifrado tanto en servicios síncronos como `asyncio`:

1. **Límite de cero exposición (`wauth/__init__.py#L231, L392`):** `WAuth.valid(key, value_to_check)` y `WAuth.async_valid(key, value_to_check)` devuelven únicamente un booleano; el secreto descifrado nunca sale del driver.
2. **Comparación en tiempo constante (`wauth/drivers/local.py#L148-L171`):** Internamente, `LocalDriver.valid_secret()` descifra el token Fernet con la clave de 32 bytes derivada vía SHA-256 del ID de máquina con salt y compara usando `hmac.compare_digest(decrypted, value_to_check)`.
3. **Línea base auditada:** `PYTHONPATH=. pytest -q --tb=no` pasa los **138 tests en 4.19s**, junto a `Pylint >= 9.5`, `98%` de cobertura y `0` hallazgos medios/altos de Bandit documentados en `SECURITY.md`.

### Instalación

```bash
pip install wauth
```

### Ejemplo ejecutable

```python
from wauth import WAuth

auth = WAuth()
auth.set("WEBHOOK_TOKEN", "s3cr3t-value")

is_ok = auth.valid("WEBHOOK_TOKEN", "s3cr3t-value")
print("Verificado sin exponer texto plano:", is_ok)
```

En handlers FastAPI o `asyncio`, `await auth.async_valid("WEBHOOK_TOKEN", candidate)` ejecuta la misma verificación en tiempo constante sin bloquear el event loop.

### Límites honestos

- **Alcance de método de instancia:** `valid()` y `async_valid()` son métodos de una instancia `WAuth`—no existe una función a nivel de módulo `wauth.valid()`.
- **Alcance ligado al host:** Las bóvedas SQLite locales están ligadas criptográficamente al ID de máquina donde se crean; migrar secretos entre hosts requiere snapshots cifrados `backup`/`restore` en lugar de replicación KMS multinodo.

¿Tus endpoints en Python siguen trayendo secretos a memoria solo para comprobar igualdad?

**Repositorio (MIT, `SECURITY.md`, 23 suites de ejemplo):** https://github.com/wisrovi/wauth
