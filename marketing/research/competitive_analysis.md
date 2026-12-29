# Competitive Analysis — WAuth

| Alternativa | Enfoque | Fortalezas | Debilidades frente a WAuth | Diferenciación de WAuth |
|---|---|---|---|---|
| `.env` en texto plano | Variables locales | Cero código | Secretos expuestos en disco sin cifrado ni TTL | Cifrado Fernet + SQLite + TTL + `rotate_key()` |
| HashiCorp Vault | KMS distribuido | Estándar enterprise multi-nodo | Demasiado pesado para apps locales, CLIs y edge | Zero-daemon, 4 deps Python, `pip install wauth` |
| `python-dotenv` | Carga `.env` | Muy popular | No cifra valores ni audita/rota claves | Cifra en SQLite (`wsqlite`) o `/run/secrets` |
| `keyring` | Llavero del SO | Integrado en desktop | Dependiente de backend gráfico/SO en headless/Docker | Dual driver local + Docker `/run/secrets` + async API |
| AWS Secrets Manager | Cloud KMS | Gestionado en nube | Coste recurrente y acoplamiento cloud | Open source MIT, offline/edge-first sin vendor lock-in |
