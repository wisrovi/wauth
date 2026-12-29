### Tweet 1/3
Guardar API keys en archivos .env en texto plano expone secretos en disco, mientras desplegar un KMS multinodo para herramientas CLI o agentes IA es excesivo.

wauth (v0.5.0 LTS, MIT) cifra secretos con Fernet ligado a tu máquina. 🧵

### Tweet 2/3
from wauth import WAuth

auth = WAuth()
auth.set("API_KEY", "secret-value")

if auth.valid("API_KEY", "secret-value"):
    print(auth.get("API_KEY"))

LocalDriver SQLite + Docker /run/secrets, rotate_key(), 138/138 pytest y 0 Bandit med/high.

### Tweet 3/3
Las bóvedas están ligadas al ID del host (migrar entre máquinas usa backup/restore cifrados).

pip install wauth

¿Cómo proteges secretos locales en Python sin usar .env?
https://github.com/wisrovi/wauth

#Python #Security #WisroviSuite
