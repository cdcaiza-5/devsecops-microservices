# Evidencias de validación (E01–E12) y pruebas automatizadas

## Escenarios de validación DevSecOps (Tabla 3 del enunciado)

Cada escenario ejecutado cuenta con su ficha en
`docs/evidencias/escenarios/`, incluyendo enlaces al Pull Request y al run
de GitHub Actions, resultado de los checks, reporte JSON de VULNMINER cuando
aplica y captura de pantalla.

| ID | Escenario | Resultado esperado | Estado | Evidencia |
|---|---|---|---|---|
| E01 | PR `feature/* → dev` sin hallazgos bloqueantes | Controles exitosos y merge habilitado | Completado | [E01.md](escenarios/E01.md) (PR #12) |
| E02 | PR `feature/* → dev` con vulnerabilidades bloqueantes | `vulnminer` sale con 1, merge bloqueado, aviso en Telegram | Pendiente S3 en `main` | — |
| E03 | PR `feature/* → test` | `branch-policy` falla, integración bloqueada | Completado | [E03.md](escenarios/E03.md) (PR #13) |
| E04 | PR `feature/* → main` | `branch-policy` falla, integración bloqueada | Completado | [E04.md](escenarios/E04.md) (PR #14) |
| E05 | PR `dev → main` | `branch-policy` falla, integración bloqueada | Completado | [E05.md](escenarios/E05.md) (PR #15) |
| E06 | PR `dev → test` con controles exitosos | Pruebas de la etapa en verde, promoción habilitada | Pendiente S2 | — |
| E07 | PR `test → main` con controles exitosos | `final-security` en verde, merge y release | Pendiente S2 + E06 | — |
| E08 | Fallo durante la ejecución del modelo (modelo vacío) | `vulnminer` sale con 2, bloqueo preventivo, aviso en Telegram | Pendiente S3 en `main` | — |
| E09 | PR con una prueba unitaria rota | `unit-tests` falla, integración bloqueada | Completado | [E09.md](escenarios/E09.md) (PR #16) |
| E10 | Corrección de vulnerabilidades de E02 y nuevo commit | El pipeline se re-ejecuta y queda en verde | Pendiente E02 | — |
| E11 | Intento de push directo y `--force` a rama protegida (`dev`) | Operación rechazada por ruleset (`GH013`) | Completado | [E11.md](escenarios/E11.md) |
| E12 | Fallo en el envío de notificación mediante Telegram | Advertencia registrada sin modificar el bloqueo del merge | Pendiente S3 en `main` | — |

## Evidencias generadas por cada ejecución del pipeline

Además de las fichas anteriores, cada ejecución de `PR Pipeline` y
`Post-merge` conserva trazabilidad en GitHub Actions:

| Evidencia | Dónde se obtiene |
|---|---|
| Reporte VULNMINER (`analysis.json`, `.html`, `.md`) | Artefacto `vulnminer-report` del job **vulnminer** (retención 14 días) y resumen del run; adjunto a los releases de `main`. |
| Pruebas unitarias (`Users`, `Orders`, `Products`) | Job **unit-tests** (`make test-unit`) y `order/target/surefire-reports/`. |
| Pruebas de integración (`Orders` Testcontainers, humo, mTLS, `order_db`, rate limits) | Job **integration-tests** (`make test-integration`) y `order/target/failsafe-reports/`. |
| Pruebas funcionales, de API y autorización (`test` y `main`) | Jobs **functional-tests**, **api-tests** y **authz-tests**. |
| Escaneo de secretos (gitleaks) | Job **secret-scan** (`make secret-scan`). |
| Verificación final de rulesets (`main`) | Job **final-security** (`ci/check_branch_protection.py`). |
