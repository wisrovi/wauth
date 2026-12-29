"""40-Episode Studio Video Series Specification for WAuth v0.5.0 LTS (5 Seasons x 8 Episodes).
Every single claim, metric, API signature, and example is 100% grounded in marketing/research/evidence_registry.json.
"""

from __future__ import annotations

COHOSTS = ["Sofia Hellen", "Ana Florence", "Claribel Dervla", "Daisy Studious"]
HOSTS = ["Dionisio Schuyler", "Andrew Chipper", "Viktor Eka", "Royston Min"]

RAW_EPISODES = [
    # SEASON 1: Bóveda Local, Fernet & API Funcional (Ep 1-8)
    ("ep01_wauth_machine_locked_intro", "T1 · Ep. 1/40", "Adiós .env en Texto Plano con WAuth",
     "¿Sigues guardando API keys y tokens en archivos .env sin cifrar en el servidor?",
     "Arranca la serie WAuth v0.5.0 LTS: bóveda cifrada con Fernet ligada a tu máquina.",
     "WAuth cifra secretos con clave de 32 bytes derivada de SHA-256 y SQLite vía wsqlite.",
     "Ep. 2/40: API funcional de 1 línea con wauth.set y get",
     ["from wauth import WAuth", "auth = WAuth()", "auth.set('API_KEY', 'secret-value')", "print(auth.get('API_KEY'))"],
     "v0.5.0 LTS MIT  |  138 Tests Passed  |  Python >=3.9", "EV-WA-001, EV-WA-003, EV-WA-006"),

    ("ep02_functional_api_shortcuts", "T1 · Ep. 2/40", "API Funcional Directa: set, get, valid, delete",
     "¿Quieres guardar o leer un secreto sin instanciar clases manualmente?",
     "En Ep. 1 vimos WAuth(); hoy usamos los atajos funcionales de wauth/__init__.py.",
     "wauth expone set(), get(), valid(), delete() y list_keys() directamente.",
     "Ep. 3/40: Auto-JSON para diccionarios y listas",
     ["import wauth", "wauth.set('DB_PASS', 's3cr3t')", "ok = wauth.valid('DB_PASS', 's3cr3t')", "wauth.delete('DB_PASS')"],
     "Functional API  |  examples/07 functional API", "EV-WA-003, EV-WA-009"),

    ("ep03_auto_json_dicts_lists", "T1 · Ep. 3/40", "Auto-JSON para Dicts y Listas Cifradas",
     "¿Serializas manualmente tus configuraciones JSON antes de cifrarlas?",
     "Tras la API funcional (Ep. 2), hoy guardamos estructuras completas cifradas.",
     "WAuth serializa y deserializa automáticamente dict y list al cifrar y descifrar.",
     "Ep. 4/40: Almacenamiento de archivos .pem y certificados",
     ["auth.set('OAUTH_CFG', {'client_id': 'app1', 'scopes': ['read']})", "cfg = auth.get('OAUTH_CFG')", "# Auto-JSON cifrado con Fernet"],
     "Auto-JSON + Pydantic v2 Validation", "EV-WA-004"),

    ("ep04_encrypted_pem_files", "T1 · Ep. 4/40", "Guarda Archivos .pem, .key y Certificados Cifrados",
     "¿Dejas llaves privadas .pem sueltas en el sistema de archivos?",
     "Con dicts cifrados listos (Ep. 3), hoy protegemos archivos completos.",
     "set_file() cifra y almacena archivos de texto y certificados en la bóveda.",
     "Ep. 5/40: Cifrado on-the-fly con encrypt() y decrypt()",
     ["from wauth import set_file", "# Cifra certificados .pem/.key dentro de la bóveda", "# Suite examples/01 file storage"],
     "File & Text Secrets  |  examples/01 file storage", "EV-WA-003, EV-WA-005, EV-WA-009"),

    ("ep05_on_the_fly_encrypt_decrypt", "T1 · Ep. 5/40", "Cifrado On-The-Fly Sin Base de Datos",
     "¿Necesitas cifrar un payload temporal sin persistirlo en SQLite?",
     "Tras guardar archivos en Ep. 4, hoy usamos cifrado directo en memoria.",
     "encrypt() y decrypt() protegen datos manualmente usando CryptoEngine sin tocar disco.",
     "Ep. 6/40: Expiración automática con TTL",
     ["from wauth import encrypt, decrypt", "token = encrypt({'user_id': 42})", "data = decrypt(token)"],
     "On-the-Fly Fernet  |  examples/22 encript - decript", "EV-WA-003, EV-WA-004, EV-WA-009"),

    ("ep06_ttl_secret_expiration", "T1 · Ep. 6/40", "Expiración Automática de Secretos con TTL",
     "¿Tus tokens temporales siguen vivos meses después de haber expirado?",
     "Con encrypt/decrypt listos (Ep. 5), hoy controlamos el tiempo de vida.",
     "WAuth soporta TTL por secreto para caducidad automática verificable.",
     "Ep. 7/40: Verificación segura con valid() sin exponer el valor",
     ["# Suite examples/02 TTL expiration", "# Asigna TTL a tokens temporales y credenciales", "# Caducidad automática en bóveda SQLite"],
     "TTL Expiration  |  examples/02 TTL expiration", "EV-WA-005, EV-WA-009"),

    ("ep07_safe_valid_verification", "T1 · Ep. 7/40", "Verifica Secretos con valid() Sin Exponer Valores",
     "¿Descifras y comparas secretos en texto plano por toda tu aplicación?",
     "Tras TTL en Ep. 6, hoy validamos credenciales sin revelar el secreto.",
     "valid() y async_valid() comprueban coincidencia sin exponer el valor real.",
     "Ep. 8/40: Persistencia SQLite respaldada por wsqlite",
     ["if auth.valid('WEBHOOK_TOKEN', incoming_token):", "    process_webhook()", "# Suite examples/18 valid method & 19 async valid"],
     "valid() & async_valid()  |  Zero Value Exposure", "EV-WA-008, EV-WA-009"),

    ("ep08_sqlite_wsqlite_persistence", "T1 · Ep. 8/40", "Persistencia SQLite + Pydantic v2 vía wsqlite",
     "¿Por qué WAuth no necesita un servidor daemon externo para persistir?",
     "Cerramos Temporada 1 tras valid() (Ep. 7) viendo la capa de almacenamiento.",
     "WAuth guarda SecretModel validado con Pydantic v2 en SQLite usando wsqlite.",
     "Temporada 2 · Ep. 9/40: Dual Driver con Docker /run/secrets",
     ["# Dependencias runtime en pyproject.toml:", "# cryptography>=41.0.0, wsqlite>=0.1.0, pydantic>=2.0.0, loguru>=0.7.0", "# Creación automática de directorios y tablas"],
     "4 Runtime Deps  |  SQLite via wsqlite", "EV-WA-002, EV-WA-005"),

    # SEASON 2: Docker Secrets, Rotación, Backup & Async (Ep 9-16)
    ("ep09_docker_secrets_dual_driver", "T2 · Ep. 9/40", "Dual Driver: Bóveda Local y Docker /run/secrets",
     "¿Tu código de secretos cambia entre tu portátil y Docker Swarm/Compose?",
     "Iniciamos Temporada 2: arquitectura dual driver en WAuth.",
     "El patrón Factory detecta y lee /run/secrets en contenedores o bóveda local.",
     "Ep. 10/40: Rotación de claves con rotate_key()",
     ["# examples/08 Docker secrets", "# LocalDriver en desarrollo -> /run/secrets en contenedor", "# Misma API WAuth sin cambiar tu código"],
     "Dual Driver Architecture  |  Docker /run/secrets", "EV-WA-005, EV-WA-009"),

    ("ep10_rotate_key_reencryption", "T2 · Ep. 10/40", "Rotación Automática de Claves con rotate_key()",
     "¿Rotar la clave maestra significa descifrar y reescribir todo a mano?",
     "Con Dual Driver listo (Ep. 9), hoy rotamos claves criptográficas.",
     "rotate_key() re-cifra automáticamente todos los secretos de la bóveda.",
     "Ep. 11/40: Snapshots cifrados con backup y restore",
     ["# examples/03 key rotation", "# auth.rotate_key() re-cifra toda la bóveda", "# Cero pérdida de secretos existentes"],
     "rotate_key()  |  examples/03 key rotation", "EV-WA-005, EV-WA-009"),

    ("ep11_encrypted_backup_restore", "T2 · Ep. 11/40", "Backup y Restore Cifrado para Migrar Bóvedas",
     "¿Cómo mueves una bóveda machine-locked de un host a otro de forma segura?",
     "Tras rotar claves en Ep. 10, hoy exportamos snapshots cifrados.",
     "Backup y restore exportan e importan snapshots cifrados entre máquinas.",
     "Ep. 12/40: API asíncrona para FastAPI y asyncio",
     ["# examples/04 backup and restore", "# Exportación e importación cifrada de bóvedas", "# Necesario al migrar entre hosts machine-locked"],
     "Encrypted Snapshots  |  Backup & Restore", "EV-WA-005, EV-WA-009, EV-WA-010"),

    ("ep12_async_secret_workflows", "T2 · Ep. 12/40", "Secretos Asíncronos con async_set y async_get",
     "¿Bloqueas tu loop de FastAPI leyendo y descifrando credenciales?",
     "Tras backups en Ep. 11, hoy pasamos a flujos asíncronos.",
     "WAuth incluye async_set, async_get, async_delete, async_backup y async_restore.",
     "Ep. 13/40: Excepciones tipadas VaultError y DecryptionError",
     ["# examples/05 async API & 19 async valid", "# async_set, async_get, async_delete, async_valid", "# Compatible con servicios FastAPI y workers async"],
     "Full Async API  |  examples/05 async API", "EV-WA-008, EV-WA-009"),

    ("ep13_custom_exceptions_security", "T2 · Ep. 13/40", "Excepciones Claras: DecryptionError y VaultError",
     "¿Un fallo de clave o secreto inexistente devuelve None silenciosamente?",
     "Con la API async lista (Ep. 12), hoy blindamos el manejo de errores.",
     "WAuth define DecryptionError, KeyNotFoundError, VaultError, BackupError y RestoreError.",
     "Ep. 14/40: Configuración declarativa con TOML",
     ["from wauth import WAuthError", "# Jerarquía: DecryptionError, KeyNotFoundError, VaultError", "# Suite examples/06 exception handling"],
     "Structured Exceptions  |  examples/06", "EV-WA-003, EV-WA-009"),

    ("ep14_toml_config_files", "T2 · Ep. 14/40", "Configuración Centralizada con Archivos TOML",
     "¿Pasas rutas de bóveda y opciones por argumentos en cada módulo?",
     "Tras excepciones en Ep. 13, hoy configuramos WAuth vía TOML.",
     "WAuth soporta archivos de configuración TOML usando tomllib estándar.",
     "Ep. 15/40: Logging estructurado con Loguru y set_verbose",
     ["# examples/09 config file", "# Soporte nativo de archivos TOML", "# Sin dependencias externas adicionales de parseo"],
     "TOML Config Support  |  examples/09", "EV-WA-009"),

    ("ep15_loguru_verbose_control", "T2 · Ep. 15/40", "Observabilidad con Loguru y set_verbose()",
     "¿Tus logs filtran trazas de depuración cuando solo quieres errores críticos?",
     "Con TOML cubierto (Ep. 14), hoy controlamos el nivel de diagnóstico.",
     "set_verbose(False) es el valor por defecto: silencia debug/info manteniendo errores.",
     "Ep. 16/40: Migrar desde archivos .env a WAuth",
     ["from wauth import set_verbose, get_verbose", "set_verbose(True)", "# Integración completa con loguru>=0.7.0"],
     "Loguru + set_verbose()  |  examples/10", "EV-WA-002, EV-WA-003, EV-WA-009"),

    ("ep16_migrate_from_env", "T2 · Ep. 16/40", "Migra de .env a Bóveda Cifrada en Minutos",
     "¿Tienes decenas de claves en un .env legado y no sabes cómo migrar?",
     "Cerramos Temporada 2 tras Loguru (Ep. 15) viendo la migración práctica.",
     "La suite examples/11 migration from env muestra la transición paso a paso.",
     "Temporada 3 · Ep. 17/40: Múltiples bóvedas aisladas",
     ["# examples/11 migration from env", "# Pasa de variables en texto plano a SQLite + Fernet", "# Código limpio sin cambiar nombres de claves"],
     "Migration Guide  |  examples/11", "EV-WA-009"),

    # SEASON 3: Patrones Enterprise, CI/CD & Auditoría (Ep 17-24)
    ("ep17_multiple_isolated_vaults", "T3 · Ep. 17/40", "Múltiples Bóvedas Aisladas por Entorno",
     "¿Mezclas secretos de staging, testing y producción en el mismo archivo?",
     "Arranca Temporada 3: arquitectura multi-bóveda y CI/CD en WAuth.",
     "examples/12 multiple vaults separa credenciales por entorno o cliente.",
     "Ep. 18/40: Mejores prácticas de seguridad",
     ["# examples/12 multiple vaults", "# Aísla secretos por servicio o entorno", "# Respaldado en SQLite local por bóveda"],
     "Multi-Vault Isolation  |  examples/12", "EV-WA-009"),

    ("ep18_security_best_practices", "T3 · Ep. 18/40", "Buenas Prácticas de Seguridad y Bandit Clean",
     "¿Tu librería de secretos ha pasado análisis estático de seguridad?",
     "Con multi-bóvedas listas (Ep. 17), hoy auditamos la seguridad de WAuth.",
     "WAuth reporta Bandit scan con 0 hallazgos medium/high en SECURITY.md.",
     "Ep. 19/40: Integración en aplicaciones web",
     ["# SECURITY.md: Bandit scan 0 medium/high findings", "# examples/13 security best practices", "# Pylint >= 9.5 y 98% test coverage documentados"],
     "Bandit 0 Med/High  |  Pylint >= 9.5", "EV-WA-007, EV-WA-009"),

    ("ep19_web_app_integration", "T3 · Ep. 19/40", "WAuth en Aplicaciones Web Python",
     "¿Cómo inyectas secretos cifrados al arrancar una API web?",
     "Tras buenas prácticas (Ep. 18), hoy conectamos WAuth a web apps.",
     "examples/14 web app integration muestra carga segura de credenciales.",
     "Ep. 20/40: Secretos seguros en pipelines CI/CD",
     ["# examples/14 web app integration", "# Carga credenciales sin exponer .env en el repo", "# Compatible con API sync y async"],
     "Web App Ready  |  examples/14", "EV-WA-009"),

    ("ep20_cicd_pipeline_secrets", "T3 · Ep. 20/40", "WAuth en Pipelines CI/CD y Automatización",
     "¿Tus scripts de CI/CD imprimen o almacenan tokens sin protección?",
     "Con web apps cubiertas (Ep. 19), hoy protegemos runners y pipelines.",
     "examples/15 CI-CD pipeline y 17 pipeline muestran uso en automatización.",
     "Ep. 21/40: Operaciones masivas con bulk operations",
     ["# examples/15 CI-CD pipeline & 17 pipeline", "# Ideal para runners locales y pipelines Python", "# Solo 4 dependencias runtime"],
     "CI/CD & Pipeline Suites  |  examples/15 & 17", "EV-WA-002, EV-WA-009"),

    ("ep21_bulk_operations", "T3 · Ep. 21/40", "Operaciones Bulk sobre Decenas de Secretos",
     "¿Necesitas importar o rotar lotes completos de credenciales?",
     "Tras CI/CD en Ep. 20, hoy vemos carga masiva de secretos.",
     "examples/16 bulk operations optimiza flujos con múltiples claves.",
     "Ep. 22/40: Comparativa de seguridad frente a texto plano",
     ["# examples/16 bulk operations", "# Gestión limpia de lotes de credenciales", "# Validación Pydantic v2 en cada registro"],
     "Bulk Operations  |  examples/16", "EV-WA-009"),

    ("ep22_security_comparison", "T3 · Ep. 22/40", "WAuth frente a .env y Configs sin Cifrar",
     "¿Qué riesgo real asumes al dejar claves en texto plano frente a Fernet?",
     "Con operaciones bulk listas (Ep. 21), hoy comparamos posturas de seguridad.",
     "examples/20 security comparison contrasta enfoques en código real.",
     "Ep. 23/40: Ejemplo completo end-to-end (Suite 21)",
     ["# examples/20 security comparison", "# Fernet (AES-128-CBC + HMAC) + SHA-256 machine key", "# Defensa en profundidad en disco local"],
     "Security Comparison  |  examples/20", "EV-WA-004, EV-WA-009"),

    ("ep23_complete_end_to_end", "T3 · Ep. 23/40", "Recorrido Completo End-to-End en Suite 21",
     "¿Cómo se ven todas las piezas de WAuth trabajando juntas?",
     "Tras comparar seguridad (Ep. 22), hoy vemos la integración completa.",
     "examples/21 complete reúne bóveda, TTL, rotación, backup y verificación.",
     "Ep. 24/40: 138 tests reales en 4.19 segundos",
     ["# examples/21 complete", "# Flujo completo: set, valid, TTL, rotate_key, backup", "# Licencia MIT abierta"],
     "End-to-End Suite  |  examples/21 complete", "EV-WA-001, EV-WA-009"),

    ("ep24_138_tests_verified", "T3 · Ep. 24/40", "138 Tests en Verde en 4.19s con Pytest",
     "¿Cuántas librerías de seguridad ejecutan 138 tests en 4 segundos sin mocks externos?",
     "Cerramos Temporada 3 tras el recorrido completo (Ep. 23) auditando tests.",
     "PYTHONPATH=. pytest -q --tb=no ejecuta 8 archivos de test: 138 passed in 4.19s.",
     "Temporada 4 · Ep. 25/40: Anatomía de CryptoEngine",
     ["$ PYTHONPATH=. pytest -q --tb=no", "# 138 passed in 4.19s (0 failed)", "# 8 archivos de test: core, drivers, vault, wauth..."],
     "138 Passed in 4.19s  |  0 Failures", "EV-WA-006"),

    # SEASON 4: Arquitectura Interna, Drivers & Límites Honestos (Ep 25-32)
    ("ep25_crypto_engine_internals", "T4 · Ep. 25/40", "Dentro de CryptoEngine: SHA-256 + Fernet",
     "¿Cómo deriva WAuth una clave de 32 bytes única para tu máquina?",
     "Arranca Temporada 4: arquitectura interna de WAuth v0.5.0 LTS.",
     "CryptoEngine genera una clave de 32 bytes mediante SHA-256 del machine ID con salt.",
     "Ep. 26/40: SecretModel con Pydantic v2",
     ["from wauth import CryptoEngine", "# Fernet (AES-128-CBC) vía cryptography>=41.0.0", "# Clave ligada a la máquina de creación"],
     "CryptoEngine  |  cryptography >=41.0.0", "EV-WA-002, EV-WA-003, EV-WA-004"),

    ("ep26_secret_model_pydantic", "T4 · Ep. 26/40", "SecretModel y Vault Tipados con Pydantic v2",
     "¿Cómo valida WAuth cada secreto antes de guardarlo en SQLite?",
     "Tras CryptoEngine en Ep. 25, hoy vemos el modelo de datos.",
     "SecretModel y Vault aplican validación Pydantic v2 sobre cada entrada.",
     "Ep. 27/40: LocalDriver vs DockerDriver Factory",
     ["from wauth import SecretModel, Vault", "# Modelos validados con pydantic>=2.0.0", "# Persistencia estructurada en wsqlite"],
     "SecretModel + Vault  |  Pydantic v2", "EV-WA-002, EV-WA-003"),

    ("ep27_local_driver_factory", "T4 · Ep. 27/40", "LocalDriver y Patrón Factory en Runtime",
     "¿Cómo cambia WAuth de bóveda local a secretos Docker sin tocar código?",
     "Con SecretModel listo (Ep. 26), hoy vemos la capa de drivers.",
     "LocalDriver gestiona la bóveda local mientras el Factory selecciona /run/secrets.",
     "Ep. 28/40: Gestión de deprecaciones limpias",
     ["from wauth import LocalDriver", "# Factory selecciona driver local o Docker /run/secrets", "# Cero reescritura entre dev y producción"],
     "LocalDriver + Factory Pattern", "EV-WA-003, EV-WA-005"),

    ("ep28_clean_deprecation_policy", "T4 · Ep. 28/40", "Evolución Sin Sorpresas: wauth/deprecation.py",
     "¿Una actualización menor rompe tus imports en producción sin aviso?",
     "Tras LocalDriver (Ep. 27), hoy vemos la política de versionado LTS.",
     "wauth v0.5.0 LTS incluye módulo de deprecación y guía MIGRATION.md.",
     "Ep. 29/40: Límite honesto del diseño machine-locked",
     ["# wauth/__init__.py: __version__ = '0.5.0', __lts__ = True", "# Módulo wauth/deprecation.py + MIGRATION.md", "# Estabilidad para proyectos en producción"],
     "v0.5.0 LTS  |  MIGRATION.md Included", "EV-WA-001"),

    ("ep29_honest_machine_locked_scope", "T4 · Ep. 29/40", "Límite Honesto: Machine-Locked vs KMS Multi-Nodo",
     "¿WAuth sustituye a HashiCorp Vault en un clúster multi-región?",
     "Tras ver LTS en Ep. 28, hoy aclaramos cuándo NO usar WAuth.",
     "Al ser machine-locked, la bóveda se vincula al host local; usa backup/restore para migrar.",
     "Ep. 30/40: Cuándo usar WAuth vs HashiCorp Vault",
     ["# Alcance honesto:", "# Machine-locked = máxima protección local sin daemon", "# Multi-host requiere backup/restore o KMS externo"],
     "Honest Scope  |  Single-Host Vault", "EV-WA-010"),

    ("ep30_wauth_vs_hashicorp_vault", "T4 · Ep. 30/40", "WAuth vs HashiCorp Vault y python-dotenv",
     "¿Necesitas levantar un clúster Vault solo para proteger 5 claves en un CLI?",
     "Siguiendo el alcance de Ep. 29, hoy comparamos 3 enfoques.",
     "Frente a .env sin cifrar y Vault pesado, WAuth da cifrado local en 4 deps.",
     "Ep. 31/40: Empaquetado Hatchling para Python 3.9–3.13",
     ["# .env: sin cifrado | Vault: daemon complejo", "# WAuth: pip install wauth (4 deps, cero daemon)", "# MIT Open Source"],
     "Zero-Daemon Encrypted Vault", "EV-WA-001, EV-WA-002"),

    ("ep31_hatchling_python_39_313", "T4 · Ep. 31/40", "Empaquetado Limpio: Python 3.9 a 3.13 y Hatchling",
     "¿Tu librería de seguridad falla al actualizar a Python 3.12 o 3.13?",
     "Tras la comparativa de Ep. 30, hoy auditamos compatibilidad.",
     "pyproject.toml soporta Python 3.9 a 3.13 con build-backend hatchling.",
     "Ep. 32/40: Calidad Pylint >= 9.5 y 98% cobertura",
     ["# pyproject.toml: requires-python >= 3.9", "# Classifiers: Python 3.9, 3.10, 3.11, 3.12, 3.13", "# Empaquetado moderno sin setup.py legado"],
     "Python 3.9–3.13  |  Hatchling Build", "EV-WA-001"),

    ("ep32_pylint_95_coverage_98", "T4 · Ep. 32/40", "Pylint >= 9.5, Ruff, MyPy y 98% Cobertura",
     "¿Qué métricas de ingeniería respaldan la base de código de WAuth?",
     "Cerramos Temporada 4 tras compatibilidad (Ep. 31) revisando calidad.",
     "README y PYLINT_REPORT.md documentan Pylint >= 9.5, 98% cobertura y 0 Bandit med/high.",
     "Temporada 5 · Ep. 33/40: WAuth + WSQLite en WisroviSuite",
     ["# Pylint >= 9.5 | 98% coverage | Bandit 0 med/high", "# 138 tests reales pasan en 4.19s", "# Código auditable en GitHub MIT"],
     "Pylint >= 9.5  |  98% Coverage", "EV-WA-006, EV-WA-007"),

    # SEASON 5: Ecosistema WisroviSuite, Casos Reales & Adopción (Ep 33-40)
    ("ep33_wauth_plus_wsqlite", "T5 · Ep. 33/40", "WAuth + WSQLite: Persistencia Cifrada",
     "¿Cómo se conectan WAuth y WSQLite dentro de WisroviSuite?",
     "Arranca la Temporada Final: integración de WAuth con el ecosistema.",
     "WAuth usa wsqlite>=0.1.0 como motor ORM tipado bajo Pydantic v2.",
     "Ep. 34/40: WAuth en agentes locales y MLOps",
     ["# Dependencia directa: wsqlite>=0.1.0", "# Pydantic v2 + SQLite + Fernet en un solo flujo", "# Ejemplo cruzado en wsqlite/examples/24_wauth"],
     "WisroviSuite  |  WAuth + WSQLite", "EV-WA-002, EV-WA-005"),

    ("ep34_wauth_for_ai_agents", "T5 · Ep. 34/40", "Protege API Keys de Agentes IA Locales con WAuth",
     "¿Tus agentes locales leen llaves de API desde archivos .env en texto plano?",
     "Tras WSQLite en Ep. 33, hoy aplicamos WAuth en entornos agénticos.",
     "Guarda tus llaves en SQLite cifrado por máquina y verifica con valid().",
     "Ep. 35/40: Whitepaper técnico y docs Sphinx",
     ["auth = WAuth()", "auth.set('LLM_TOKEN', token)", "# Cifrado Fernet en disco local"],
     "AI Agent Secret Vault  |  Machine-Locked", "EV-WA-003, EV-WA-004"),

    ("ep35_whitepaper_and_sphinx_docs", "T5 · Ep. 35/40", "Whitepaper Técnico y Documentación Sphinx",
     "¿Buscas la especificación criptográfica y guías de arquitectura completas?",
     "Tras proteger agentes en Ep. 34, hoy revisamos la documentación.",
     "El repo incluye wauth-technical-whitepaper.pdf, SECURITY.md y docs Sphinx.",
     "Ep. 36/40: Cómo probar las 23 suites de ejemplo",
     ["# wauth-technical-whitepaper.pdf en raíz del repo", "# SECURITY.md + Sphinx docs (tema Furo)", "# ReadTheDocs: wauth.readthedocs.io"],
     "Technical Whitepaper + SECURITY.md", "EV-WA-007"),

    ("ep36_twenty_three_example_suites", "T5 · Ep. 36/40", "23 Suites de Ejemplos: De 00 base a 22 encript",
     "¿Por dónde empiezas a dominar WAuth en menos de una tarde?",
     "Con la documentación clara (Ep. 35), hoy recorremos los 23 ejemplos.",
     "Desde 00 base hasta 22 encript - decript cubren cada patrón real.",
     "Ep. 37/40: Patrones de rotación y expiración combinados",
     ["# 23 directorios en examples/", "# 00 base -> 08 Docker secrets -> 22 encript - decript", "# Código listo para adaptar"],
     "23 Example Suites  |  Ready to Run", "EV-WA-009"),

    ("ep37_combined_ttl_and_rotation", "T5 · Ep. 37/40", "Combina TTL + rotate_key() en Producción",
     "¿Cómo mantienes higiene criptográfica continua en servicios de larga vida?",
     "Tras las 23 suites (Ep. 36), hoy combinamos expiración y rotación.",
     "TTL caduca secretos temporales mientras rotate_key() renueva la clave maestra.",
     "Ep. 38/40: Validación constante en webhooks y APIs",
     ["# TTL automático + rotate_key() periódico", "# Snapshots backup/restore cifrados", "# Sin downtime en servicios locales"],
     "TTL + rotate_key() + Backup", "EV-WA-005"),

    ("ep38_webhook_validation_pattern", "T5 · Ep. 38/40", "Valida Webhooks y Tokens sin Exponer el Secreto",
     "¿Tus endpoints cargan el secreto en memoria cada vez que validan un header?",
     "Siguiendo la higiene de Ep. 37, hoy blindamos verificación de tokens.",
     "valid() y async_valid() devuelven booleano sin filtrar el valor descifrado.",
     "Ep. 39/40: Auditoría transparente antes de adoptar",
     ["ok = auth.valid('HOOK_SECRET', header_token)", "# O en asyncio: await auth.async_valid(...)", "# Cero exposición innecesaria del valor"],
     "Safe Validation  |  valid() / async_valid()", "EV-WA-008"),

    ("ep39_audit_before_adopting", "T5 · Ep. 39/40", "Cómo Auditar WAuth Antes de Llevarlo a Producción",
     "¿Qué deberías verificar antes de adoptar una librería de secretos?",
     "Tras validación segura (Ep. 38), hoy repasamos el checklist de auditoría.",
     "Corre los 138 tests en 4.19s, revisa SECURITY.md y evalúa el alcance machine-locked.",
     "Ep. 40/40: Gran Final — Instala WAuth hoy mismo",
     ["$ PYTHONPATH=. pytest -q --tb=no  # 138 passed", "# Revisa SECURITY.md y wauth/core.py", "# Licencia MIT 100% auditable"],
     "138 Tests + SECURITY.md + MIT", "EV-WA-001, EV-WA-006, EV-WA-007"),

    ("ep40_grand_finale_start_today", "T5 · Ep. 40/40", "Final de Serie: Protege tus Secretos Hoy Mismo",
     "¿Listo para eliminar archivos .env en texto plano de tus proyectos Python?",
     "Llegamos al Episodio 40/40 tras recorrer 5 temporadas de WAuth v0.5.0 LTS.",
     "Instala con pip install wauth, guarda tu primer secreto y audita todo en GitHub MIT.",
     "Serie completa · ¡Nos vemos en GitHub!",
     ["pip install wauth", "from wauth import WAuth", "auth = WAuth(); auth.set('API_KEY', 'secret')", "# Repo MIT: https://github.com/wisrovi/wauth"],
     "40/40 Completado  |  MIT  |  github.com/wisrovi/wauth", "EV-WA-001, EV-WA-003, EV-WA-006"),
]


def _phonetic_es(text: str) -> str:
    out = text
    replacements = [
        ("WAuth", "doble ve oz"),
        ("wauth", "doble ve oz"),
        ("WSQLite", "doble ve esecuelait"),
        ("wsqlite", "doble ve esecuelait"),
        ("Fernet", "fernet"),
        ("CryptoEngine", "cripto ényin"),
        ("LocalDriver", "lócal dráiver"),
        ("SecretModel", "sícret módel"),
        ("Pydantic", "paidántic"),
        ("SQLite", "esecuelait"),
        ("FastAPI", "fast eipi ai"),
        ("Loguru", "logúru"),
        ("Hatchling", "jáchling"),
        ("Sphinx", "esfincs"),
        ("Bandit", "bándit"),
        ("Pylint", "pailint"),
        ("pytest", "pai test"),
        ("asyncio", "eísinc io"),
        ("pip install", "pip instal"),
    ]
    for k, v in replacements:
        out = out.replace(k, v)
    return out


def get_episodes() -> list[dict]:
    episodes = []
    for idx, item in enumerate(RAW_EPISODES):
        slug, ep_badge, title, hook, recap, solution, next_ep, code, metric, ev = item
        cohost = COHOSTS[idx % len(COHOSTS)]
        host = HOSTS[idx % len(HOSTS)]
        acts = [
            ("ACTO 1  |  HOOK", hook, _phonetic_es(f"¡Ojo! {hook}"), "#38bdf8", "HOST_A", cohost),
            ("ACTO 2  |  RECAP & CONTEXTO", recap, _phonetic_es(recap), "#6366f1", "HOST_A", cohost),
            ("ACTO 3  |  SOLUCIÓN & DATOS", solution, _phonetic_es(solution), "#10b981", "HOST_B", host),
            ("ACTO 4  |  PRUEBA & SIGUIENTE", f"pip install wauth  |  {next_ep}", _phonetic_es(f"Pruébalo en diez segundos con pip install doble ve oz, link en el comentario fijado. {next_ep}."), "#38bdf8", "HOST_B", host),
        ]
        episodes.append({
            "num": idx + 1,
            "slug": slug,
            "ep_badge": f"Serie WAuth  |  {ep_badge}",
            "title": title,
            "cohost": cohost,
            "acts": acts,
            "code": code,
            "metric": metric,
            "evidence": ev,
        })
    return episodes
