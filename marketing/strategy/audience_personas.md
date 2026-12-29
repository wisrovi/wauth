# Audience Personas — WAuth
- **PERSONA A — Enterprise / Security:** Bandit 0 medium/high, Pylint >=9.5, rotación de claves, verificación sin exponer valores (`valid()`).
- **PERSONA B — DevOps / MLOps:** Docker `/run/secrets`, almacenamiento de `.pem`/`.key`, integración en pipelines CI/CD (`15 CI-CD pipeline`, `17 pipeline`).
- **PERSONA C — Developer / Builder:** `pip install wauth`, reemplazo directo de `.env` en 3 líneas (`auth.set` / `auth.get`).
