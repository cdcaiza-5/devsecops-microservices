# DevSecOps para microservicios con VULNMINER

Proyecto Integrador Parcial II de Desarrollo de Software Seguro (ESPE).
Pipeline DevSecOps en GitHub Actions que protege los microservicios de
**SecureShop** integrando el modelo de minería de datos **VULNMINER**
(metodología SEMMA, OWASP Top 10:2025 y OWASP API Security Top 10:2023),
flujo obligatorio de ramas `feature/* → dev → test → main`, Repository
Rulesets, CODEOWNERS y notificaciones automatizadas mediante Telegram.

## Arquitectura de la solución

![Arquitectura DevSecOps de SecureShop con VULNMINER](docs/arquitectura.png)

Los diagramas detallados en Mermaid (flujo del pipeline, ramas y
microservicios) y las decisiones de diseño se documentan en
[`docs/ARQUITECTURA.md`](docs/ARQUITECTURA.md).

```mermaid
flowchart LR
    DEVL["Local · feature/*<br/>make scan / test-unit"] -->|PR| BP["branch-policy"]
    BP --> CTRL["Controles por etapa<br/>build · vulnminer · secret-scan<br/>unit · integration · (E2E) · (final-security)"]
    CTRL --> MG["merge-gate<br/>fail-closed"]
    MG -->|Rulesets + CODEOWNERS| MERGE["dev → test → main<br/>Post-merge + Release"]
    CTRL -.->|vulnminer-report| TG["telegram-notify (workflow_run)<br/>environment: telegram → Bot API"]
```

## Aplicación de Secure by Design, Shift Left Security y DevSecOps

La solución materializa los tres principios solicitados en la sección 3 del
enunciado:

| Principio | Cómo se aplica en el proyecto |
|---|---|
| **Secure by Design** | Comunicación externa exclusivamente por HTTPS en el gateway Traefik (`:8443`), mTLS interno entre microservicios, sellos HMAC de integridad en Products y Orders, confirmaciones firmadas con Ed25519 y triggers de integridad en `order_db`. En el pipeline, `PR Pipeline` ejecuta código del PR con `permissions: contents: read` y sin secretos; las credenciales de Telegram solo existen en el entorno `telegram` de `telegram-notify.yml` (`workflow_run` desde `main`), que nunca hace checkout del PR ni incluye fragmentos de código en las alertas. Los rulesets bloquean push directo/forzado sin bypass para administradores, y `CODEOWNERS` exige revisión del otro integrante al editar `.github/`, `ci/`, `VULNMINER/`, `Makefile`, `.vulnminerignore` o `.gitleaks.toml`. |
| **Shift Left Security** | Cada desarrollador puede ejecutar los mismos controles del pipeline en local antes de abrir un PR (`make scan`, `make secret-scan`, `make test-unit`). Ante cada Pull Request (`opened`, `synchronize`, `reopened` y `edited`), VULNMINER analiza únicamente los archivos modificados respecto de la rama base, detecta posibles vulnerabilidades desde la etapa `dev` y retroalimenta al desarrollador en el resumen del run y mediante alertas de Telegram antes de que el código avance a `test` o `main`. |
| **DevSecOps** | Seguridad y calidad forman parte del mismo flujo automatizado y obligatorio. Los controles son progresivos por etapa (`dev → test → main`), operan en modo *fail-closed* (códigos `0/1/2` de VULNMINER y `merge-gate` contra jobs omitidos), conservan trazabilidad por commit/PR en el artefacto `vulnminer-report`, validan los controles tras cada integración (`Post-merge`) y publican releases en `main` con el reporte adjunto. |

## Estructura del repositorio

| Ruta | Contenido |
|---|---|
| `api-gateway/` | Gateway Traefik: enrutamiento, TLS, redirección HTTP y límites de tasa |
| `ms-users-nestjs/` | Users Service (NestJS, Node 24): autenticación JWT, usuarios, roles, MFA y menús |
| `product-service/` | Products Service (FastAPI, Python 3.12): catálogo con sello de integridad HMAC |
| `order/` | Orders Service (Spring Boot, Java 21): pedidos, confirmaciones Ed25519 e integridad |
| `sakai-react/` | Frontend Next.js (plantilla Sakai, excluido de VULNMINER en `.vulnminerignore`) |
| `VULNMINER/` | Modelo de minería de datos (SEMMA) y su CLI, reutilizados del laboratorio 1 |
| `.github/` | Workflows (`pr-pipeline.yml`, `post-merge.yml`, `telegram-notify.yml`), `CODEOWNERS` y plantillas |
| `ci/` | Scripts de validación (`validate_branches.py`, `check_branch_protection.py`), `rulesets/`, `apply-rulesets.sh`, fixtures y pruebas |
| `tests/` | Suites end-to-end contra el gateway (`functional`, `api`, `authz`) |
| `compose.yaml`, `docker/`, `observability/` | Orquestación local, bases de datos PostgreSQL/MySQL con TLS y observabilidad |
| `scripts/` | Certificados TLS locales, seed de demostración y pruebas de humo |
| `.vulnminerignore`, `.gitleaks.toml` | Exclusiones de análisis estático y configuración de gitleaks |
| `docs/` | Arquitectura, pipeline, protección de ramas, evidencias de escenarios y guías de SecureShop |

## Flujo y protección de ramas

El repositorio aplica obligatoriamente el flujo secuencial:

```text
feature/*  ──(PR)──▶  dev  ──(PR)──▶  test  ──(PR)──▶  main
```

- **Integraciones permitidas:** `feature/* → dev`, `dev → test` y `test → main` (siempre mediante Pull Request desde este repositorio).
- **Integraciones bloqueadas automáticamente:** `feature/* → test` (E03), `feature/* → main` (E04), `dev → main` (E05) y cualquier otra combinación.
- **Protección con Repository Rulesets:** `ramas-principales`, `checks-dev`, `checks-test` y `checks-main` bloquean borrado, push directo y push forzado (E11), exigen merge commits, descartan aprobaciones obsoletas ante nuevos commits, ligan los checks a GitHub Actions (`integration_id` 15368) y no permiten bypass ni para administradores.
- **CODEOWNERS:** cualquier cambio en `.github/`, `ci/`, `VULNMINER/`, `Makefile`, `.vulnminerignore` o `.gitleaks.toml` requiere la aprobación del otro integrante.

Detalle completo y comandos de reaplicación en [`docs/PROTECCION_RAMAS.md`](docs/PROTECCION_RAMAS.md).

## Integración del modelo VULNMINER

VULNMINER reutiliza el clasificador supervisado entrenado con metodología
SEMMA en el laboratorio 1 (TF-IDF de palabras y caracteres + 24 señales
estáticas, `scikit-learn==1.9.1`, Python 3.14) para clasificar hallazgos en
**OWASP Top 10:2025** (6 categorías evaluadas) y **OWASP API Security
Top 10:2023** (4 categorías evaluadas).

- **Alcance del análisis:** `make scan` invoca `vulnminer scan . --changed-only --base-ref <BASE_REF>`, analizando únicamente los archivos modificados en el PR y excluyendo pruebas, seeds, `sakai-react/`, `ci/fixtures/` y `VULNMINER/` mediante [`.vulnminerignore`](.vulnminerignore).
- **Política de bloqueo:** bloquea hallazgos localizados con severidad `>= medium` (`--fail-on-severity medium` por defecto).
- **Reportes generados:** `analysis.json`, `analysis.html` y `analysis.md` (con `repository`, `commit`, `run_url`, metadatos del PR, `result` y `findings[].blocking`), publicados en el resumen del job y guardados como artefacto `vulnminer-report` durante 14 días incluso si el análisis falla.

| Código | Estado (`result.status`) | Comportamiento en el pipeline |
|---:|---|---|
| `0` | `approved` | Sin hallazgos bloqueantes; el check `vulnminer` pasa |
| `1` | `blocked` | Al menos un hallazgo con severidad `>= medium`; el merge se bloquea y se dispara alerta |
| `2` | `error` | Error de ejecución o modelo ausente/dañado (E08); bloqueo preventivo, reporte de error y alerta |

## Pipeline DevSecOps y controles por etapa

Los workflows solo invocan objetivos del [`Makefile`](Makefile) (salvo los
scripts de políticas en `ci/`), lo que garantiza paridad entre local y CI.

| Check | Qué ejecuta | `dev` | `test` | `main` |
|---|---|:---:|:---:|:---:|
| `branch-policy` | `ci/validate_branches.py` | ✓ | ✓ | ✓ |
| `build` | `make build` (`compose config` + `build`) | ✓ | ✓ | ✓ |
| `vulnminer` | `make install-vulnminer`, `make scan` y `make test-vulnminer` si cambia `VULNMINER/` | ✓ | ✓ | ✓ |
| `secret-scan` | `make secret-scan` (gitleaks) | ✓ | ✓ | ✓ |
| `unit-tests` | `make install`, `make test-unit` (Users, Orders, Products) | ✓ | ✓ | ✓ |
| `integration-tests` | `make up`, `make test-integration` (Testcontainers, humo, mTLS, `order_db`, rate limits) | ✓ | ✓ | ✓ |
| `functional-tests` | `make up`, `make test-functional` | — | ✓ | ✓ |
| `api-tests` | `make up`, `make test-api` | — | ✓ | ✓ |
| `authz-tests` | `make up`, `make test-authz` | — | ✓ | ✓ |
| `final-security` | `ci/check_branch_protection.py` (rulesets activos y CODEOWNERS) | — | — | ✓ |
| `merge-gate` | Exige `success` en todos los controles obligatorios de la etapa | ✓ | ✓ | ✓ |

Tras cada merge, [`post-merge.yml`](.github/workflows/post-merge.yml) vuelve
a ejecutar los controles sobre el código ya integrado; en `main`, crea el
release `vAAAA.MM.DD.<run>` adjuntando `analysis.json`, `.html` y `.md`.
Consulta [`docs/PIPELINE.md`](docs/PIPELINE.md) para el detalle técnico.

## Notificaciones por Telegram

Las alertas se envían mediante un workflow separado (`telegram-notify.yml`)
disparado por `workflow_run` sobre `PR Pipeline` desde `main` y asociado al
entorno `telegram`:

- **Secretos requeridos (solo en el entorno `telegram` de GitHub):**
  - `TELEGRAM_BOT_TOKEN`
  - `TELEGRAM_CHAT_ID`
  ```bash
  gh secret set TELEGRAM_BOT_TOKEN --env telegram
  gh secret set TELEGRAM_CHAT_ID --env telegram
  ```
- **Contenido:** repositorio, autor, commit, número de PR, rama origen → destino, microservicios afectados, total de vulnerabilidades, categorías/severidades, estado y enlace al run. Nunca envía `evidence.line_excerpt` ni credenciales.
- **Tolerancia a fallos (E12):** un error de Telegram emite `::warning::` y no modifica el bloqueo del merge.

## Requisitos previos

- **Docker Engine / Docker Desktop** y **Docker Compose v2**.
- **Node.js 24** para scripts locales (`setup-local-tls.mjs`, `seed.mjs`), Users Service y suites `node --test`.
- **Java 21** para ejecutar Orders Service y sus pruebas con `./mvnw`.
- **Python 3.12** para Products Service y **Python 3.14** para VULNMINER (`scikit-learn==1.9.1`).
- **OpenSSL** para generar certificados TLS/mTLS locales.
- **GitHub CLI (`gh`)** si deseas aplicar o verificar rulesets y secretos.

## Instalación, configuración y ejecución local

### 1. Clonar y configurar variables y certificados TLS

```bash
git clone https://github.com/cdcaiza-5/devsecops-microservices.git
cd devsecops-microservices
cp .env.example .env
```

Sustituye en `.env` los valores de ejemplo por secretos locales (no subas
`.env` ni `credentials/` a Git) y genera la CA y certificados TLS/mTLS:

```bash
make certs
```

La CA local queda en `credentials/public/ca.crt` y las claves privadas en
`credentials/private/` (ignoradas por Git).

### 2. Levantar el stack y cargar los datos de demostración

```bash
make down
make up
node scripts/seed.mjs
```

[`scripts/seed.mjs`](scripts/seed.mjs) crea en orden el rol de registro,
usuarios, roles y menús (`users-service`), categorías y productos con sello
HMAC (`product-service`), cinco pedidos de ejemplo mediante la API de
`orders-service` y verifica `GET /api/v1/orders/integrity`. La aplicación
queda disponible en `https://localhost:8443` (el puerto HTTP `8088`
redirige a HTTPS).

#### Cuentas de demostración (entorno local)

Contraseña por defecto del seed: `ClaveSegura2026!` (configurable con
`SEED_PASSWORD`). El login admite 5 intentos por minuto por IP; el sexto
responde `429`.

| Usuario | Roles |
|---|---|
| `jperez` | `ADMIN` |
| `amendoza` | `OPERADOR` |
| `cvega` | `CLIENTE`, `OPERADOR` |
| `mgomez` | `CLIENTE` |
| `lcastro` | `CLIENTE` |

### 3. Ejecutar localmente los controles del pipeline

Todos los objetivos del [`Makefile`](Makefile) devuelven un código distinto
de `0` cuando fallan:

```bash
make install                # dependencias de Users (npm ci) y Products (pip)
make install-vulnminer      # VULNMINER con scikit-learn==1.9.1 (Python 3.14)
make build                  # valida compose.yaml y construye las imágenes
make test-unit              # Users (vitest), Orders (mvnw test), Products (unittest)
make secret-scan            # gitleaks sobre archivos seguidos por Git
make scan BASE_REF=origin/dev  # análisis VULNMINER de cambios locales
```

Con el stack levantado (`make up`):

```bash
make test-integration       # Orders Testcontainers + humo + mTLS + order_db + rate limits
make test-functional        # flujos funcionales contra https://localhost:8443
make test-api               # contrato de endpoints
make test-authz             # autenticación y autorización (401/403/404)
make down                   # detiene el stack y borra volúmenes
```

Controles adicionales de políticas y modelo:

```bash
make test-vulnminer
python3 -m unittest discover -s ci/tests
python3 ci/validate_branches.py feature/mi-cambio dev
python3 ci/check_branch_protection.py --repository cdcaiza-5/devsecops-microservices
```

## Referencia rápida de la API de Órdenes

Todas las rutas entran por el gateway (`https://localhost:8443`) y exigen
`Authorization: Bearer <accessToken>`, salvo la clave pública y los
endpoints de salud (`/ping`, `/api/v1/health`, `/api/v1/health/products`,
`/api/v1/health/orders`).

| Método | Ruta | Quién | Qué hace |
|---|---|---|---|
| `POST` | `/api/v1/orders` | `CLIENTE` (propios); `OPERADOR`, `ADMIN` (cualquiera) | Crea un pedido `PENDING` con precios desde `product_db` (máx. 5 `PENDING` por usuario) |
| `GET` | `/api/v1/orders` | `OPERADOR`, `ADMIN` | Lista todos los pedidos (paginado, `size` máx. 100) |
| `GET` | `/api/v1/orders/me` | Autenticado | Lista los pedidos propios |
| `GET` | `/api/v1/orders/{id}` | Dueño, `OPERADOR`, `ADMIN` | Consulta un pedido; un pedido ajeno responde `404` |
| `PATCH` | `/api/v1/orders/{id}/status` | `OPERADOR`, `ADMIN` (dueño solo cancela `PENDING`) | Transiciones de estado con separación de funciones |
| `DELETE` | `/api/v1/orders/{id}` | `ADMIN` | Eliminación lógica (`204`) |
| `GET` | `/api/v1/orders/{id}/confirmation` | Dueño, `OPERADOR`, `ADMIN` | Confirmación firmada con Ed25519 |
| `GET` | `/api/v1/orders/integrity` | `OPERADOR`, `ADMIN` | Verificación multibase de sellos HMAC, usuarios y productos |
| `GET` | `/api/v1/orders/confirmation/public-key` | Público | Clave pública Ed25519 para verificar confirmaciones |

Ejemplos completos con `curl` y respuestas `201/400/401/403/404` en
[`docs/GUIA-PEDIDOS.md`](docs/GUIA-PEDIDOS.md).

## Escenarios de validación y evidencias

El cumplimiento de los 12 escenarios de la tabla 3 (E01–E12), con enlaces a
PR, ejecuciones de GitHub Actions, reportes JSON, capturas y salidas de
verificación, se centraliza en
[`docs/evidencias/README.md`](docs/evidencias/README.md).

## Integrantes y aportes

| Integrante | GitHub | Aportes principales (Parcial II y base SecureShop) |
|---|---|---|
| Carlos Caiza | [`cdcaiza-5`](https://github.com/cdcaiza-5) | Arranque del repositorio y contrato `Makefile`; integración CLI de VULNMINER con códigos `0/1/2` y reporte JSON estructurado (C1); `PR Pipeline` y `Post-merge` por etapas con `branch-policy`, `final-security` y `merge-gate` (C2); Repository Rulesets por etapa y `CODEOWNERS` (C3); arquitectura y documentación raíz (C4); ejecución y evidencias de escenarios (C5). Base SecureShop: STRIDE, Zero Trust, auditoría y pruebas de integración de Orders. |
| Sebastián Lasso | [`Sebaslv1503`](https://github.com/Sebaslv1503) | Integración de prueba PostgreSQL de Products en `make test-integration` (S1); suites `tests/functional`, `tests/api` y `tests/authz` contra el gateway (S2); bot y workflow aislado de notificaciones por Telegram (S3); guion de defensa y ramas de demostración en vivo (S4). Base SecureShop: mitigaciones STRIDE, rate limits, integridad de productos, despliegue en Render y pruebas de Users. |

## Documentación técnica

- [Arquitectura DevSecOps (Mermaid y PNG)](docs/ARQUITECTURA.md)
- [Pipeline de GitHub Actions](docs/PIPELINE.md)
- [Protección de ramas, Rulesets y CODEOWNERS](docs/PROTECCION_RAMAS.md)
- [Evidencias de escenarios E01–E12 y pruebas](docs/evidencias/README.md)
- [Modelo de minería de datos VULNMINER](VULNMINER/README.md)
- [Guía de pedidos](docs/GUIA-PEDIDOS.md)
- [Mitigaciones de seguridad](docs/GUIA-MITIGACIONES.md)
- [Matriz STRIDE](docs/STRIDE.md)
- [Docker Compose local](docs/GUIA-DOCKER-COMPOSE.md)
- [Despliegue en Render](docs/GUIA-CI-CD-RENDER.md)
