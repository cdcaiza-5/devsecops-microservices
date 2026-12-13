# DevSecOps para microservicios con VULNMINER

Proyecto Integrador Parcial II de Desarrollo de Software Seguro (ESPE).
Pipeline de GitHub Actions que analiza cada Pull Request con el modelo de
minería de datos VULNMINER (OWASP Top 10:2025 y OWASP API Security Top 10),
aplica el flujo de ramas `feature/* → dev → test → main`, bloquea las
integraciones inseguras y notifica por Telegram.

> En construcción. El reparto de tareas, los contratos entre componentes y el
> cronograma están en [docs/PLAN_TRABAJO.md](docs/PLAN_TRABAJO.md).

## Estructura

| Ruta | Contenido |
|---|---|
| `services/` | Microservicios `auth-service`, `catalog-service`, `order-service` |
| `tests/` | Pruebas de integración, funcionales, de API y de autorización |
| `VULNMINER/` | Modelo de minería de datos (SEMMA) y su CLI, reutilizados del laboratorio 1 |
| `.github/workflows/` | Pipeline de PR, controles tras el merge y notificador de Telegram |
| `ci/` | Scripts del pipeline y configuración de los rulesets |
| `docs/` | Arquitectura, plan de trabajo, evidencias y guion de la defensa |

## Flujo de ramas

Solo se permiten `feature/* → dev`, `dev → test` y `test → main`, siempre por
Pull Request. Cualquier otra combinación y el push directo a las ramas
protegidas se bloquean.

## Autores

Carlos Caiza y Sebastián Lasso.
