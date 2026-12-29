---
title: "Deja de guardar API keys en archivos .env en texto plano: cifrado Fernet ligado a la máquina con WAuth"
published: false
tags:
  - python
  - security
  - spanish
  - opensource
---

Guardar claves de API y archivos `.pem` en archivos `.env` en texto plano expone secretos en disco, mientras que desplegar un KMS multinodo para servicios locales, agentes de IA o herramientas CLI suele ser excesivo.

## La solución (`wauth` v0.5.0 LTS, MIT)

`wauth` (Python `>=3.9`, 4 dependencias core: `cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`) cifra secretos con Fernet usando una clave de 32 bytes derivada mediante SHA-256 del ID de máquina con salt, persistida en SQLite a través de `wsqlite`.

### Instalación

```bash
pip install wauth
```

### Ejemplo ejecutable

```python
from wauth import WAuth

auth = WAuth()
auth.set("API_KEY", "secret-value")

if auth.valid("API_KEY", "secret-value"):
    value = auth.get("API_KEY")
    print("Secreto verificado:", value)
```

Para payloads en memoria de tipo `dict` o `list`, los métodos de instancia `auth.encrypt()` y `auth.decrypt()` en `WAuth` ofrecen serialización JSON automática (mientras que las funciones a nivel de módulo `wauth.encrypt`/`wauth.decrypt` aceptan `str` o `bytes`).

## 4 diferenciadores arquitectónicos

1. **Factory Dual-Driver (`LocalDriver` y `/run/secrets`):** Cambia automáticamente entre bóvedas SQLite cifradas en local y `/run/secrets` en Docker Swarm/Compose.
2. **Ciclo de vida completo y API asíncrona:** Incluye `rotate_key()`, expiración TTL por secreto, snapshots cifrados `backup`/`restore`, `valid()`/`async_valid()` y `async_set`/`async_get`.
3. **Auditada y probada (`138 passed in 4.19s`):** La ejecución directa de `PYTHONPATH=. pytest -q --tb=no` pasa los 138 tests, acompañada de `Pylint >= 9.5`, `98%` de cobertura y `0` hallazgos medios/altos de Bandit documentados en `SECURITY.md`.
4. **Alcance honesto ligado al host:** La bóveda está vinculada al ID de la máquina donde se crea; migrar entre hosts requiere usar `backup`/`restore` cifrados en lugar de replicación KMS multinodo.

¿Tus servicios locales en Python o agentes de IA siguen leyendo claves desde archivos `.env` en texto plano?

**Repositorio (MIT, 23 suites de ejemplos):** https://github.com/wisrovi/wauth
