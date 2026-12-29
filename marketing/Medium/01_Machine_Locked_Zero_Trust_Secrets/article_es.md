# Deja de guardar API keys en archivos `.env` en texto plano: cifrado Fernet ligado a máquina con WAuth

## Cómo `wauth` v0.5.0 LTS combina cifrado Fernet, derivación de clave SHA-256 por machine ID, persistencia SQLite (`wsqlite`) y un factory Dual-Driver con Docker `/run/secrets`

En servicios Python locales, agentes IA y herramientas CLI, los equipos suelen caer en uno de dos extremos: dejar API keys y archivos `.pem` en archivos `.env` en texto plano en disco, o desplegar un demonio KMS multi-nodo para flujos de un solo host.

---

## 1. El Problema Técnico

Las configuraciones `.env` en texto plano introducen tres riesgos operativos:

1. **Secretos sin cifrar en reposo:** Cualquier backup, capa de contenedor o lectura local expone credenciales en claro.
2. **Sin rotación ni caducidad:** Las variables de entorno estáticas no ofrecen rotación integrada (`rotate_key()`) ni expiración TTL por secreto.
3. **Deriva entre desarrollo y Docker:** El código escrito para archivos locales suele reescribirse al leer `/run/secrets` en Docker Swarm o Compose.

---

## 2. Decisiones Arquitectónicas

`wauth` (`v0.5.0`, `__lts__ = True`, MIT, Python `>=3.9`, empaquetado con `hatchling`) mantiene **4 dependencias runtime** (`cryptography>=41.0.0`, `wsqlite>=0.1.0`, `pydantic>=2.0.0`, `loguru>=0.7.0`) y estructura la gestión de secretos en cuatro decisiones:

- **Fernet + clave derivada con SHA-256:** `CryptoEngine` deriva una clave de 32 bytes del machine ID con salt y soporta cifrado al vuelo sin base de datos.
- **Persistencia SQLite vía `wsqlite`:** `SecretModel` y `Vault` validan registros con Pydantic v2 y guardan entradas cifradas en SQLite local.
- **Factory Dual-Driver:** Cambia automáticamente entre `LocalDriver` (bóveda SQLite cifrada) y `/run/secrets` de Docker según el entorno de ejecución.
- **Ciclo de vida y API async:** Soporta `rotate_key()`, expiración TTL, snapshots cifrados `backup`/`restore`, verificación `valid()` / `async_valid()` sin exponer valores y `async_set` / `async_get` / `async_delete`.

---

## 3. Implementación y Código Real

Instala el paquete:

```bash
pip install wauth
```

Ejemplo completo verificado contra `wauth` (`v0.5.0 LTS`):

```python
from wauth import WAuth

auth = WAuth()
auth.set("API_KEY", "secret-value")

if auth.valid("API_KEY", "secret-value"):
    value = auth.get("API_KEY")
    print("Verified secret:", value)
```

Para payloads temporales en memoria, `auth.encrypt()` y `auth.decrypt()` sobre una instancia `WAuth` protegen dicts y listas directamente mediante serialización auto-JSON (mientras que las funciones a nivel de módulo `wauth.encrypt`/`decrypt` aceptan `str` o `bytes`).

---

## 4. Trade-offs y Límites Honestos

- **Alcance vinculado al host:** Al derivarse la clave del machine ID local, las bóvedas quedan ligadas al host donde se crearon. Migrar secretos entre servidores requiere snapshots cifrados `backup`/`restore` en lugar de replicación KMS multi-nodo transparente.
- **No es un KMS multi-región:** Si tu arquitectura exige distribución centralizada multi-región entre decenas de servidores, combina contenedores con `/run/secrets` o usa un KMS externo.

---

## 5. Verificación y Resultados Observados

- **Ejecución directa de tests (`PYTHONPATH=. pytest -q --tb=no`):** **138 passed in 4.19s** (`0` fallos en 8 archivos de test en `test/`).
- **Calidad y seguridad documentadas (`README.md` y `SECURITY.md`):** **Pylint ≥ 9.5**, **98% de cobertura de tests** y **escaneo Bandit con 0 hallazgos medium/high**.
- **23 suites de ejemplos:** Ejemplos reproducibles desde `examples/00 base` y `examples/08 Docker secrets` hasta `examples/22 encript - decript`.

---

## 6. Conclusiones

Si tus servicios Python, scripts CI/CD o agentes IA locales siguen leyendo archivos `.env` en texto plano, `wauth` aporta cifrado Fernet, persistencia SQLite, rotación de claves y paridad con Docker `/run/secrets` en 4 dependencias.

¿Tus servicios Python locales y agentes IA siguen leyendo API keys desde archivos `.env` en texto plano?

---

## Recursos

- **Repositorio GitHub (MIT, 23 suites de ejemplos):** https://github.com/wisrovi/wauth
