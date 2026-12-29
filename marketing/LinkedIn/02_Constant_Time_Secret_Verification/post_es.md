Verificación de Secretos en Tiempo Constante Sin Exponer Valores en Python con WAuth

Llamar a get() y comparar secretos con == en tu aplicación expone credenciales en texto plano en memoria y abre canales laterales de tiempo.

En wauth (v0.5.0 LTS, MIT, Python >=3.9, 4 dependencias core), auth.valid() y auth.async_valid() verifican un token candidato contra la bóveda cifrada usando hmac.compare_digest dentro de LocalDriver.valid_secret() sin devolver jamás el secreto descifrado al código llamador.

Capacidades clave verificadas:
- Verificación sin exposición: WAuth.valid(key, value_to_check) mantiene el secreto descifrado dentro del driver en lugar de devolver texto plano a tu endpoint.
- Comparación en tiempo constante: LocalDriver.valid_secret() usa hmac.compare_digest() para mitigar ataques de temporización junto con async_valid() para servicios FastAPI/asyncio.
- Postura de seguridad auditada: PYTHONPATH=. pytest -q --tb=no pasa 138 tests en 4.19s, acompañado de Pylint >= 9.5, 98% de cobertura y 0 hallazgos medios/altos de Bandit documentados en SECURITY.md.

Instala y prueba:
pip install wauth

from wauth import WAuth

auth = WAuth()
auth.set("WEBHOOK_TOKEN", "s3cr3t-value")

is_ok = auth.valid("WEBHOOK_TOKEN", "s3cr3t-value")
print("Verificado sin exponer texto plano:", is_ok)

Límites honestos: valid() es un método de instancia en WAuth (no existe una función de módulo wauth.valid()), y las bóvedas locales están ligadas al ID de la máquina donde se crean (la migración entre hosts usa backup/restore cifrados).

¿Tus servicios Python siguen trayendo secretos a memoria solo para comprobar igualdad?

https://github.com/wisrovi/wauth

#Python #Security #DevSecOps #OpenSource #WisroviSuite
