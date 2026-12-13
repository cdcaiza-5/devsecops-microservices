# Evidencias automatizadas

Las evidencias se generan al ejecutar las pruebas; no se guardan en el repositorio porque pueden contener datos del entorno.

| Evidencia | Dónde se obtiene |
|---|---|
| Pruebas unitarias de Orders (Surefire) | `order/target/surefire-reports/` tras `cd order && ./mvnw -B test`, o el job **Orders mvn verify** en GitHub Actions. |
| Pruebas de integración de Orders (Failsafe) | `order/target/failsafe-reports/` tras `cd order && ./mvnw -B verify`, o el job **Orders mvn verify**. |
| Pruebas de Users Service (Vitest) | Salida de `npx vitest run` en `ms-users-nestjs`, o el job **Users vitest**. |
| Escaneo de secretos (gitleaks) | Job **Secret scan**. |
| Stack completo, HTTPS, mTLS, rate limits y rechazo de SQL directo | Job **Build and smoke test**. |

Como evidencia verificable, conserva el enlace al run de GitHub Actions y el commit asociado.
