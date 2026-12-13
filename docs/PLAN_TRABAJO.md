# Plan de trabajo: Proyecto Integrador Parcial II

Entrega y defensa: **martes 15/12/2026, en horario de clase**. La defensa es
individual: cada uno debe poder explicar y modificar también la parte del otro.

## Reglas desde ahora

- **Nada de push directo a `dev`, `test` ni `main`**, aunque los rulesets se
  activen recién en la tarea C3. Todo cambio entra por Pull Request.
- Cada tarea va en su propia rama `feature/<tema>`, creada desde `dev`
  actualizado, con PR hacia `dev`. Las promociones `dev → test → main` también
  son PR.
- Cada uno abre y fusiona sus propios PR; el otro los revisa. La participación
  se evalúa con commits y PR en GitHub (sección 7.4 del enunciado).
- Commits: `tipo(alcance): verbo en imperativo` (`feat`, `fix`, `test`, `ci`,
  `docs`, `chore`), cuerpo a 72 columnas.
- Ningún secreto en el repositorio, issues, PR ni chat grupal. El token del bot
  de Telegram se pasa por mensaje privado y se guarda solo en GitHub.

## Reparto

### Carlos (`cdcaiza-5`, admin): modelo, pipeline y protección de ramas

| Tarea | Rama | Entregable | Cuándo |
|---|---|---|---|
| C1 | `feature/cli-exit-codes` | CLI con códigos 0/1/2 (tabla 1), `--fail-on-severity`, `--commit`, `--source-branch`, `--target-branch`, `--repository`, `--run-url`; reporte JSON con los campos del [contrato 3](#3-reporte-json-c1-produce-s3-consume); reporte de error cuando el análisis falla; pruebas | dom 13 (primero, desbloquea S3) |
| C2 | `feature/pr-pipeline` | `.github/workflows/pr-pipeline.yml` (validación de ramas, build, VULNMINER desde el commit base, pruebas por etapa, validación final en `main`, `merge-gate`), `ci/validate_branches.py`, `.github/workflows/post-merge.yml` (controles tras el merge y release en `main`); retirar `VULNMINER/.github/` | lun 14 mañana |
| C3 | `feature/branch-protection` | `.github/CODEOWNERS`, `ci/apply-rulesets.sh`, `ci/rulesets/*.json` exportados, ajustes del repositorio, entorno `telegram` con sus secretos | lun 14 mediodía |
| C4 | `feature/docs-readme` | `README.md` raíz completo y diagrama de arquitectura (Mermaid + PNG) | lun 14 noche |

Escenarios a ejecutar y documentar: **E01, E06, E07, E08, E11, E12** (E08 y E12
requieren permisos de admin).

### Sebastián (`Sebaslv1503`, write): microservicios, pruebas y notificaciones

| Tarea | Rama | Entregable | Cuándo |
|---|---|---|---|
| S1 | `feature/auth-service` y `feature/catalog-order-services` | Tres servicios FastAPI según el [contrato 2](#2-microservicios), Dockerfiles sin root, `services/docker-compose.yml` con healthchecks, `services/requirements-dev.txt`, pruebas unitarias por servicio | dom 13 – lun 14 mañana |
| S2 | `feature/e2e-tests` | `tests/integration`, `tests/functional`, `tests/api`, `tests/authz` contra los servicios levantados | lun 14 mañana |
| S3 | `feature/telegram-notifier` | Bot y grupo, `ci/notify_telegram.py`, `.github/workflows/telegram-notify.yml`, `docs/TELEGRAM.md` según el [contrato 4](#4-artefacto-y-notificación-c2-produce-s3-consume) | lun 14 mediodía |
| S4 | `feature/demo-runbook` | `docs/DEMO_DEFENSA.md` (cómo disparar cada escenario en vivo) y `docs/EVIDENCIAS/` | lun 14 noche |

Escenarios a ejecutar y documentar: **E02, E10, E03, E04, E05, E09**.

## Cronograma

| Momento | Carlos | Sebastián |
|---|---|---|
| Dom 13 | C1 | S1 |
| Lun 14 mañana | C2 | S1, S2 |
| Lun 14 mediodía | Promover `dev → test → main` (lleva el notificador a `main`), luego C3 | S3 |
| Lun 14 tarde | Escenarios propios | Escenarios propios |
| Lun 14 noche | C4, ensayo cruzado | S4, ensayo cruzado |
| Mar 15 | Ensayo final antes de clase | Ensayo final antes de clase |

El notificador usa `workflow_run`, que GitHub solo dispara si el workflow existe
en `main`. Por eso la primera promoción completa debe hacerse antes de los
escenarios E02 y E08.

## Contratos para trabajar en paralelo

### 1. Makefile (servicios ↔ workflows)

Los jobs del pipeline (C2) solo llaman a estos objetivos del `Makefile` raíz; los
servicios y pruebas (S1, S2) los hacen pasar. Todos fallan con código ≠ 0.

| Objetivo | Qué ejecuta | Implementa | Etapas |
|---|---|---|---|
| `make install` | `pip install -r services/requirements-dev.txt` | S1 | todas |
| `make build` | `compileall` + `docker compose build` | S1 | dev, test, main |
| `make up` / `make down` | levanta los servicios y espera los healthchecks | S1 | — |
| `make test-unit` | `services/<servicio>/tests/unit` de cada servicio | S1 | dev, test, main |
| `make test-integration` | `tests/integration` (incluye llamada order → catalog) | S2 | dev, test, main |
| `make test-functional` | `tests/functional` | S2 | test, main |
| `make test-api` | `tests/api` | S2 | test, main |
| `make test-authz` | `tests/authz` | S2 | test, main |
| `make test-vulnminer` | pruebas de `VULNMINER/` | C1 | si cambia `VULNMINER/` |

### 2. Microservicios

- Python 3.14, FastAPI, SQLite con SQLAlchemy, un paquete `app/` por servicio.
- Puertos: `auth-service` 8001, `catalog-service` 8002, `order-service` 8003.
  Las pruebas leen `AUTH_URL`, `CATALOG_URL`, `ORDER_URL` (por defecto
  `http://localhost:<puerto>`).
- Todos exponen `GET /health`.
- JWT HS256 con el secreto en la variable `JWT_SECRET` (nunca en el código);
  roles `user` y `admin`. Contraseñas con PBKDF2 o bcrypt.
- Endpoints mínimos:
  - `auth-service`: `POST /auth/register`, `POST /auth/login` →
    `{"access_token": ...}`, `GET /auth/me`.
  - `catalog-service`: `GET /products`, `GET /products/{id}`,
    `POST /products` (solo `admin`).
  - `order-service`: `POST /orders` (consulta el producto en `catalog-service`
    por HTTP), `GET /orders` (solo las propias), `GET /orders/{id}` (dueño o
    `admin`; si no, 404).
- `services/.env.example` con todas las variables; el `.env` real no se sube.
- Antes de abrir cada PR: `make scan` sin hallazgos bloqueantes.

### 3. Reporte JSON (C1 produce, S3 consume)

`vulnminer scan` escribe `analysis.json`. Además de los campos actuales, C1
agrega `repository`, `commit`, `run_url`, `pr.source`, `pr.target`, `result` y
`findings[].blocking`:

```json
{
  "tool": "VULNMINER",
  "repository": "cdcaiza-5/devsecops-microservices",
  "commit": "a8c42f1…",
  "run_url": "https://github.com/…/actions/runs/123",
  "pr": {"number": "25", "author": "developer01", "title": "…",
         "source": "feature/login", "target": "dev"},
  "summary": {"microservices": 3, "files_analyzed": 4, "potential_findings": 2},
  "result": {"status": "blocked", "exit_code": 1, "blocking_findings": 2,
             "policy": "severity >= medium", "error": null},
  "findings": [{
    "id": "40D97215299F",
    "microservice": "order-service",
    "file": "order-service/app/reports.py",
    "line": 11,
    "owasp_top10_2025": [{"code": "A05:2025", "name": "Injection", "confidence": 0.81}],
    "owasp_api_2023": [],
    "severity_estimate": "high",
    "confidence": 0.75,
    "problem": "…",
    "recommendations": ["…"],
    "blocking": true,
    "evidence": {"description": "…", "line_excerpt": "…", "cwe": "CWE-89"}
  }]
}
```

- `result.status`: `approved` (código 0), `blocked` (código 1) o `error`
  (código 2). Con `error`, `findings` va vacío y `result.error` trae el motivo.
- Rutas relativas a `services/`, que es la raíz del análisis.

### 4. Artefacto y notificación (C2 produce, S3 consume)

- El workflow se llama **`PR Pipeline`** (`.github/workflows/pr-pipeline.yml`)
  y sube el artefacto **`vulnminer-report`** con `analysis.json`, `.html` y
  `.md`, incluso cuando el análisis falla.
- `telegram-notify.yml` se dispara con `workflow_run` (`workflows: ["PR
  Pipeline"]`, `types: [completed]`), corre en el job con
  `environment: telegram` y usa los secretos `TELEGRAM_BOT_TOKEN` y
  `TELEGRAM_CHAT_ID`. Nunca hace checkout ni ejecuta código del PR.
- Notifica solo cuando `result.status` es `blocked` o `error`, con los campos de
  la figura 9: repositorio, desarrollador, commit, número de PR, rama origen →
  destino, microservicios, total de vulnerabilidades, categorías y severidades,
  estado y enlace a la ejecución.
- Datos confiables: `workflow_run.head_sha`, `workflow_run.html_url`,
  `repository.full_name`. Todo lo que viene del artefacto es no confiable:
  escapar HTML, recortar longitudes y **nunca** enviar `evidence.line_excerpt`
  ni otro fragmento de código.
- Un error de Telegram se registra con `::warning::` y el job termina en 0: el
  bloqueo del merge no depende de la notificación (E12).

### 5. Checks requeridos (C2 define, C3 configura)

Los nombres llevan la rama destino para que el check de un PR `dev → test` no
cuente para un PR `dev → main` sobre el mismo commit.

| Check | dev | test | main |
|---|---|---|---|
| `branch-policy / <destino>` | ✓ | ✓ | ✓ |
| `build / <destino>` | ✓ | ✓ | ✓ |
| `vulnminer / <destino>` | ✓ | ✓ | ✓ |
| `unit-tests / <destino>` | ✓ | ✓ | ✓ |
| `integration-tests / <destino>` | ✓ | ✓ | ✓ |
| `functional-tests / <destino>` | – | ✓ | ✓ |
| `api-tests / <destino>` | – | ✓ | ✓ |
| `authz-tests / <destino>` | – | ✓ | ✓ |
| `final-security / main` | – | – | ✓ |
| `merge-gate / <destino>` | ✓ | ✓ | ✓ |

## Escenarios (tabla 3)

| ID | Responsable | Cómo se dispara |
|---|---|---|
| E01 | Carlos | PR `feature/*` limpio → `dev` |
| E02 | Sebastián | PR `feature/*` → `dev` con SQL armado con f-string y `verify=False` |
| E03 | Sebastián | PR `feature/*` → `test` |
| E04 | Sebastián | PR `feature/*` → `main` |
| E05 | Sebastián | PR `dev` → `main` |
| E06 | Carlos | PR `dev` → `test` con controles exitosos |
| E07 | Carlos | PR `test` → `main` con controles exitosos |
| E08 | Carlos | Variable `VULNMINER_MODEL_PATH` apuntando a un archivo inexistente y re-ejecución |
| E09 | Sebastián | PR con una prueba unitaria rota |
| E10 | Sebastián | Commit que corrige E02 en el mismo PR |
| E11 | Carlos | `git push origin dev` directo (y con `--force`) |
| E12 | Carlos | `TELEGRAM_CHAT_ID` inválido de forma temporal |

Cada escenario deja en `docs/EVIDENCIAS/E0X.md`: enlace al PR y a la ejecución,
reporte JSON y captura de pantalla (y de Telegram cuando aplique).

## Antes de la defensa (ambos)

- Explicarse mutuamente las partes del otro.
- Practicar cambios en vivo: subir o bajar `--fail-on-severity`, agregar un
  check requerido al ruleset, cambiar el texto de la notificación.
- Tener ramas listas para disparar en vivo E02, E03, E05, E08 y E11.
