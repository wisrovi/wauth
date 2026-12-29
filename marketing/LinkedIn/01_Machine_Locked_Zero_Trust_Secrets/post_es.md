Deja de guardar API keys y archivos .pem en .env en texto plano: cifrado Fernet ligado a máquina con persistencia SQLite

Dejar credenciales en archivos .env en texto plano expone secretos en disco, mientras que desplegar un demonio KMS multi-nodo para servicios locales, CLIs o contenedores edge suele ser excesivo.

WAuth (v0.5.0 LTS, MIT, Python >=3.9) cifra secretos con Fernet (mediante cryptography>=41.0.0) usando una clave de 32 bytes derivada con SHA-256 del machine ID con salt, persistida en SQLite vía wsqlite:

from wauth import WAuth

auth = WAuth()
auth.set("API_KEY", "secret-value")
ok = auth.valid("API_KEY", "secret-value")
value = auth.get("API_KEY")

Tres capacidades verificadas desde el primer minuto:
1. 138 tests unitarios pasando en 4.19s (pytest), más Pylint >= 9.5, 98% de cobertura y 0 hallazgos medium/high de Bandit documentados en SECURITY.md.
2. Factory Dual-Driver compatible con bóvedas SQLite cifradas locales y Docker Swarm/Compose /run/secrets, además de rotate_key(), expiración TTL y backup/restore cifrado.
3. Soporte completo de flujos asíncronos (async_set, async_get, async_valid), cifrado on-the-fly con encrypt()/decrypt() y 23 suites de ejemplos.

Alcance arquitectónico honesto: al estar la clave vinculada al host donde se creó la bóveda, migrar secretos entre servidores requiere backup/restore cifrado en lugar de replicación KMS multi-nodo transparente.

Desliza la guía técnica de 7 diapositivas adjunta para ver la arquitectura Dual-Driver y el ciclo de vida verificado de los secretos.

¿Tus servicios Python locales y agentes IA siguen leyendo API keys desde archivos .env en texto plano?

Pruébalo en 10s: pip install wauth
GitHub (MIT): https://github.com/wisrovi/wauth

#Python #CyberSecurity #DevSecOps #OpenSource #WisroviSuite
