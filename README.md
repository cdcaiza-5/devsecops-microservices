# DevSecOps para microservicios con VULNMINER

Proyecto Integrador Parcial II de Desarrollo de Software Seguro (ESPE).
Pipeline de GitHub Actions que analiza cada Pull Request de SecureShop con el
modelo de minería de datos VULNMINER (OWASP Top 10:2025 y OWASP API Security
Top 10), aplica el flujo de ramas `feature/* → dev → test → main`, bloquea las
integraciones inseguras y notifica por Telegram.

> En construcción: el pipeline por etapas, la protección de ramas y las
> notificaciones se incorporan en los próximos PR.

SecureShop es una plataforma backend compuesta por API Gateway (Traefik), Users
Service (NestJS), Products Service (FastAPI), Orders Service (Spring Boot),
PostgreSQL y MySQL. El repositorio también contiene `sakai-react`, el frontend;
esta guía describe los servicios backend y la infraestructura.

## Estructura

| Ruta | Contenido |
|---|---|
| `api-gateway/` | Gateway Traefik: rutas, TLS y límites de tasa |
| `ms-users-nestjs/` | Users Service (NestJS): autenticación, usuarios, roles y menús |
| `product-service/` | Products Service (FastAPI): productos y categorías con sello de integridad |
| `order/` | Orders Service (Spring Boot): pedidos, confirmaciones firmadas e integridad |
| `sakai-react/` | Frontend (Next.js, plantilla Sakai) |
| `compose.yaml`, `docker/`, `observability/` | Orquestación local, bases de datos con TLS y observabilidad |
| `scripts/` | Certificados locales, seed y pruebas de humo |
| `VULNMINER/` | Modelo de minería de datos (SEMMA) y su CLI, reutilizados del laboratorio 1 |
| `.github/` | Workflows del pipeline y plantillas de PR e issues |
| `docs/` | Guías de SecureShop, matriz STRIDE, evidencias y enunciados |

## Flujo de ramas

Solo se permiten `feature/* → dev`, `dev → test` y `test → main`, siempre por
Pull Request. Cualquier otra combinación y el push directo a las ramas
protegidas se bloquean.

## Integrantes y aportes

| Integrante | GitHub | Aportes principales |
|---|---|---|
| Carlos Caiza | [`cdcaiza-5`](https://github.com/cdcaiza-5) | Modelo de amenazas STRIDE (sección 1 del informe); repositorio, plan y CI base (#1–#7); validación Zero Trust de users/products (#10); identificador de correlación en logs y `order_audit` (#11); escaneo de secretos y `mvn verify` en la CI (#12); `scripts/seed.mjs` (#13); pruebas de integración de Órdenes (#14–#18); README (#20). |
| Sebastián | [`Sebaslv1503`](https://github.com/Sebaslv1503) | Mitigaciones de `feature/sebastian-stride-mitigations` (#8): Users en producción por defecto, límite de login por IP, rate limits del gateway, separación de funciones en pedidos, integridad de productos y despliegue en Render; cuota de pedidos con bloqueo por usuario (#9); pruebas de Users en la CI (#12); verificación de integridad en el seed (#13); `docs/STRIDE.md` (#19); evidencias (#21). |

## Requisitos

- Docker Desktop y Docker Compose v2.
- Node.js 24 para los scripts locales (`setup-local-tls.mjs`, `seed.mjs`) y Users Service.
- Java 21 para ejecutar Orders Service fuera de Docker.
- OpenSSL para generar claves locales.

## Configuración local y certificados

1. Crea la configuración local: `cp .env.example .env` (en PowerShell: `Copy-Item .env.example .env`).
2. Sustituye en `.env` todos los valores de ejemplo por secretos aleatorios locales. No guardes `.env` ni claves privadas en Git.
3. Genera certificados locales desde la raíz: `node scripts/setup-local-tls.mjs`.
4. La CA para solicitudes HTTPS queda en `credentials/public/ca.crt`; las claves privadas locales permanecen bajo `credentials/private/` y están excluidas de Git.

## Levantar el entorno y cargar datos

Desde la raíz del proyecto, con una base vacía:

```bash
docker compose down -v
docker compose up -d --build --wait
node scripts/seed.mjs
```

[`scripts/seed.mjs`](scripts/seed.mjs) hace todo el seed en orden:

1. Rol de registro, usuarios, roles y menús (users-service).
2. Categorías y productos (product-service, con sello de integridad).
3. Cinco pedidos creados por la API de orders-service para `mgomez` y `lcastro`: 2 `PENDING`, 1 `CONFIRMED`, 1 `COMPLETED` y 1 `CANCELLED`. No se insertan por SQL porque `order_db` rechaza filas sin sello.
4. Comprueba con `GET /api/v1/orders/integrity` que ningún pedido tenga hallazgos.

Se puede repetir sin duplicar pedidos. Las cuentas demo usan la contraseña del seed de users-service; para otra, define `SEED_PASSWORD`. Si `EMAIL_MFA_ENABLED=true`, define también `DEMO_ACCESS_CODE`.

La aplicación queda en `https://localhost:8443`.

### Cuentas de demostración

Solo para el entorno local; las crea el seed de users-service con la contraseña `ClaveSegura2026!`.

| Usuario | Roles |
|---|---|
| `jperez` | ADMIN |
| `amendoza` | OPERADOR |
| `cvega` | CLIENTE y OPERADOR |
| `mgomez` | CLIENTE |
| `lcastro` | CLIENTE |

El login admite 5 intentos por minuto por IP; el sexto responde `429`.

## API de Órdenes

Todas las rutas pasan por el gateway (`https://localhost:8443`) y exigen `Authorization: Bearer <accessToken>`, salvo la clave pública.

| Método | Ruta | Quién | Qué hace |
|---|---|---|---|
| `POST` | `/api/v1/orders` | CLIENTE (para sí); OPERADOR y ADMIN (para cualquier usuario) | Crea un pedido `PENDING`. Nombre, SKU y precio salen de product_db; se ignoran los que envíe el cliente. Máximo 5 `PENDING` por usuario. |
| `GET` | `/api/v1/orders` | OPERADOR, ADMIN | Lista todos los pedidos, paginado (`size` máximo 100). |
| `GET` | `/api/v1/orders/me` | Cualquier usuario | Sus propios pedidos. |
| `GET` | `/api/v1/orders/{id}` | Dueño, OPERADOR, ADMIN | Un pedido. Uno ajeno responde `404`, igual que uno inexistente. |
| `PATCH` | `/api/v1/orders/{id}/status` | OPERADOR, ADMIN; el dueño solo cancela si está `PENDING` | Cambia el estado: `PENDING → CONFIRMED/CANCELLED`, `CONFIRMED → COMPLETED/CANCELLED`. Nadie confirma ni completa su propio pedido. |
| `DELETE` | `/api/v1/orders/{id}` | ADMIN | Eliminación lógica (`204`). |
| `GET` | `/api/v1/orders/{id}/confirmation` | Dueño, OPERADOR, ADMIN | Estado del correo de confirmación firmado (Ed25519). |
| `GET` | `/api/v1/orders/integrity` | OPERADOR, ADMIN | Verificación multibase: sellos HMAC, usuarios y productos. |
| `GET` | `/api/v1/orders/confirmation/public-key` | Público | Clave pública para verificar las confirmaciones. |

### Ejemplos

Desde la raíz, con el entorno levantado y el seed cargado:

```bash
G=https://localhost:8443
CA=credentials/public/ca.crt

# Login (la respuesta trae accessToken)
TOKEN=$(curl -s --cacert $CA -X POST $G/api/v1/auth/login -H 'Content-Type: application/json' \
  -d '{"identifier":"mgomez","password":"<contraseña demo>"}' | jq -r .accessToken)

# Id de un producto
PRODUCT=$(curl -s --cacert $CA -H "Authorization: Bearer $TOKEN" "$G/api/v1/products/?page=1&limit=1" | jq -r '.[0].id')
```

**201: pedido creado.** El precio y el total los fija product_db.

```bash
curl -s --cacert $CA -X POST $G/api/v1/orders -H "Authorization: Bearer $TOKEN" -H 'Content-Type: application/json' \
  -d "{\"items\":[{\"productId\":\"$PRODUCT\",\"quantity\":1}]}"
```

```json
{"id":"5e43b655-…","userId":"ac36afbb-…","status":"PENDING","total":1200.00,"version":0,"integrityValid":true,
 "items":[{"productSku":"PROD-001","productName":"Laptop Lenovo ThinkPad","unitPrice":1200.00,"quantity":1,"subtotal":1200.00}]}
```

**400: datos inválidos** (`{"items":[]}`):

```json
{"status":400,"error":"Bad Request","message":"Datos de entrada inválidos","fieldErrors":{"items":"must not be empty"}}
```

**401: sin token** (`curl -s --cacert $CA $G/api/v1/orders/me`):

```json
{"status":401,"error":"Unauthorized","message":"Se requiere un token de acceso"}
```

**403: rol insuficiente** (un CLIENTE en `GET /api/v1/orders`):

```json
{"status":403,"error":"Forbidden","message":"Requiere rol ADMIN u OPERADOR"}
```

**404: pedido ajeno** (`lcastro` pide el pedido de `mgomez`):

```json
{"status":404,"error":"Not Found","message":"Orden no encontrada"}
```

Las respuestas de error incluyen además `timestamp`, `path` y `fieldErrors`.

## Pruebas automatizadas

Los workflows del pipeline solo llaman a objetivos del [`Makefile`](Makefile), y
los mismos comandos sirven en local desde la raíz:

| Objetivo | Qué ejecuta | Requiere |
|---|---|---|
| `make build` | Valida Compose y construye las imágenes | Docker, Node.js 24 |
| `make test-unit` | Users (vitest), Orders (unitarias) y Products (unittest) | `make install`, Java 21 |
| `make up` | Levanta el stack con TLS y crea el rol de registro | Docker, Node.js 24 |
| `make test-integration` | Orders con Testcontainers, humo, mTLS, integridad de `order_db` y límites del gateway | `make up` |
| `make test-functional`, `make test-api`, `make test-authz` | Suites contra el gateway | `make up` |
| `make secret-scan` | gitleaks sobre todo el repositorio | Docker |
| `make install-vulnminer` | VULNMINER con `scikit-learn==1.9.1`, la versión con que se entrenó el modelo | Python 3.14 |
| `make scan` | VULNMINER sobre los cambios frente a `origin/dev` (`BASE_REF`); opciones extra en `SCAN_ARGS` | `make install-vulnminer` |
| `make down` | Detiene el stack y borra sus volúmenes | Docker |

## Evidencias y reportes

Dónde se encuentra cada evidencia: [docs/evidencias/README.md](docs/evidencias/README.md).

## Documentación técnica

- [Guía de pedidos](docs/GUIA-PEDIDOS.md)
- [Mitigaciones de seguridad](docs/GUIA-MITIGACIONES.md)
- [Matriz STRIDE](docs/STRIDE.md)
- [Compose](docs/GUIA-DOCKER-COMPOSE.md)
- [CI/CD y Render](docs/GUIA-CI-CD-RENDER.md)
