# Arquitectura DevSecOps — SecureShop + VULNMINER

Este documento describe la arquitectura de integración continua segura
implementada para **SecureShop** con el modelo de minería de datos
**VULNMINER** (metodología SEMMA, OWASP Top 10:2025 y OWASP API Security
Top 10:2023), GitHub Actions, Repository Rulesets y notificaciones por
Telegram.

![Arquitectura DevSecOps de SecureShop con VULNMINER](arquitectura.png)

## 1. Vista general del pipeline y aislamiento de secretos

```mermaid
flowchart LR
    subgraph Dev["Entorno local del desarrollador"]
        F["Rama feature/*<br/>desde dev"]
        L["Controles locales<br/>make scan / test-unit"]
        F --> L
    end

    subgraph GH["GitHub · cdcaiza-5/devsecops-microservices"]
        PR["Pull Request<br/>feature/* → dev → test → main"]
        RS["Repository Rulesets + CODEOWNERS<br/>sin push directo, sin bypass"]
    end

    subgraph CI["PR Pipeline (código del PR · contents: read · sin secretos)"]
        BP["1. branch-policy<br/>valida origen → destino"]
        subgraph Controls["2. Controles por etapa"]
            B["build<br/>Compose + imágenes"]
            VM["vulnminer (SEMMA)<br/>OWASP 2025 + API 2023<br/>códigos 0 / 1 / 2"]
            SS["secret-scan<br/>gitleaks"]
            UT["unit-tests<br/>Users · Orders · Products"]
            IT["integration-tests<br/>Testcontainers + humo + mTLS"]
            E2E["test / main:<br/>functional · api · authz"]
            FS["main:<br/>final-security (rulesets API)"]
        end
        MG["3. merge-gate<br/>falla si algún check falla u omite"]
        ART["Artefacto vulnminer-report<br/>analysis.json · .html · .md"]
        BP --> Controls --> MG
        VM --> ART
    end

    subgraph Notify["telegram-notify (workflow_run desde main · environment: telegram)"]
        TN["Lee vulnminer-report como dato<br/>no confiable (sin checkout del PR)"]
        TG["Telegram Bot API (HTTPS)<br/>avisa si blocked o error"]
        TN --> TG
    end

    subgraph Post["Post-merge (push a dev / test / main)"]
        PM["Re-ejecuta controles de la etapa"]
        REL["En main: GitHub Release<br/>con reporte VULNMINER"]
        PM --> REL
    end

    L --> PR
    PR --> CI
    MG --> RS
    RS -->|Merge aprobado| Post
    ART -.-> TN
```

## 2. Flujo obligatorio de ramas

```mermaid
flowchart LR
    FEAT["feature/*"] -->|Permitido · PR| DEV["dev<br/>(integración)"]
    DEV -->|Permitido · PR| TEST["test<br/>(validación E2E)"]
    TEST -->|Permitido · PR| MAIN["main<br/>(versión estable + release)"]

    FEAT -.->|Bloqueado · E03| TEST
    FEAT -.->|Bloqueado · E04| MAIN
    DEV -.->|Bloqueado · E05| MAIN
```

## 3. Arquitectura de microservicios protegidos (SecureShop)

```mermaid
flowchart TB
    Client["Cliente / Pruebas E2E<br/>HTTPS :8443 (CA local)"] --> GW["API Gateway · Traefik<br/>TLS, redirección HTTP :8088, rate limits"]

    GW --> US["Users Service · NestJS (Node 24)<br/>Auth JWT, roles, menús, MFA"]
    GW --> PS["Products Service · FastAPI (Python 3.12)<br/>Catálogo + sello HMAC"]
    GW --> OS["Orders Service · Spring Boot (Java 21)<br/>Pedidos + HMAC + firmas Ed25519"]
    GW --> FE["Frontend · Next.js<br/>sakai-react"]

    OS <-->|mTLS interno| US
    OS <-->|mTLS interno| PS

    US --> UDB[("PostgreSQL<br/>users_db (TLS)")]
    PS --> PDB[("PostgreSQL<br/>product_db (TLS)")]
    OS --> ODB[("MySQL<br/>order_db (TLS + triggers)")]
```

## 4. Decisiones clave de diseño

- **Aislamiento de secretos:** `PR Pipeline` ejecuta código del PR con
  `permissions: contents: read` y sin acceso a secretos. Las credenciales
  `TELEGRAM_BOT_TOKEN` y `TELEGRAM_CHAT_ID` existen únicamente en el
  entorno `telegram` usado por `telegram-notify.yml` (evento
  `workflow_run` desde `main`), que nunca hace checkout del PR.
- **Integración fail-closed:** `vulnminer scan` comunica el resultado por
  códigos de salida (`0` aprobado, `1` hallazgos bloqueantes, `2` error
  preventivo) y genera siempre `analysis.json`, `.html` y `.md`.
- **Cierre del hueco de jobs omitidos:** `merge-gate` exige que todos los
  controles obligatorios de la etapa hayan terminado en `success`, evitando
  que un job en `skipped` satisfaga un check requerido de GitHub.
- **Independencia de notificaciones:** un fallo al contactar Telegram emite
  `::warning::` y termina en `0`, sin alterar nunca el estado de bloqueo
  del Pull Request.
