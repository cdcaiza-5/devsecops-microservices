# Contrato entre SecureShop y los workflows de GitHub Actions.
# Los jobs del pipeline solo invocan estos objetivos. Cada objetivo debe
# terminar con un código distinto de 0 cuando falla (fail-closed).

PYTHON   ?= python3
ENV_FILE ?= .env.example
COMPOSE  ?= docker compose --env-file $(ENV_FILE)
# Las pruebas contra el gateway confían en la CA local de `make certs`.
NODE_TEST = NODE_EXTRA_CA_CERTS=credentials/public/ca.crt node --test
# `make scan`: rama contra la que se comparan los cambios, carpeta de reportes y
# opciones extra de la CLI (C1 y C2 las pasan aquí, sin editar este archivo).
BASE_REF   ?= origin/dev
REPORT_DIR ?= reportes
SCAN_ARGS  ?=

.PHONY: install install-vulnminer certs build up down test-unit test-integration \
	test-functional test-api test-authz test-vulnminer secret-scan scan

install: ## Dependencias locales de pruebas de Users y Products
	cd ms-users-nestjs && npm ci
	$(PYTHON) -m pip install -r product-service/requirements.txt

install-vulnminer: ## VULNMINER con las versiones con que se entrenó el modelo
	$(PYTHON) -m pip install -r VULNMINER/requirements.txt -e VULNMINER

certs: ## Certificados TLS locales en credentials/ (no se suben a Git)
	node scripts/setup-local-tls.mjs

build: certs ## Valida Compose y construye las imágenes
	$(COMPOSE) config --quiet
	$(COMPOSE) build

up: certs ## Levanta el stack, espera los healthchecks y crea el rol de registro
	$(COMPOSE) up --build --detach --wait --wait-timeout 180
	$(COMPOSE) exec -T users node dist/database/bootstrap-client-role.js

down: ## Detiene el stack y borra sus volúmenes
	$(COMPOSE) down --volumes --remove-orphans

test-unit: ## Unitarias: Users (vitest), Orders (surefire), Products (unittest)
	cd ms-users-nestjs && npx vitest run
	cd order && ./mvnw -B test
	cd product-service && $(PYTHON) -m unittest tests.test_product_integrity

test-integration: ## Orders con Testcontainers; con `make up`: humo, mTLS, integridad y gateway
	cd order && ./mvnw -B verify
	$(COMPOSE) run --rm --no-deps -e PRODUCT_DB_INTEGRATION=1 product-db-bootstrap -m unittest tests.test_postgres_integrity
	COMPOSE="$(COMPOSE)" sh scripts/smoke-test.sh
	node --test api-gateway/tests/rate-limit.integration.test.mjs

test-functional: ## Seed idempotente y flujos completos; requiere `make up`
	COMPOSE_ENV_FILE=$(ENV_FILE) node scripts/seed.mjs
	$(NODE_TEST) 'tests/functional/**/*.test.mjs'

test-api: ## Seed idempotente y contrato de endpoints; requiere `make up`
	COMPOSE_ENV_FILE=$(ENV_FILE) node scripts/seed.mjs
	$(NODE_TEST) 'tests/api/**/*.test.mjs'

test-authz: ## Seed idempotente y autenticación/autorización; requiere `make up`
	COMPOSE_ENV_FILE=$(ENV_FILE) node scripts/seed.mjs
	$(NODE_TEST) 'tests/authz/**/*.test.mjs'

test-vulnminer: ## Pruebas del modelo y la CLI de VULNMINER
	cd VULNMINER && $(PYTHON) -m unittest discover -s tests

# Solo los archivos que sigue Git, con sus cambios locales: credentials/ y las
# salidas de compilación están ignoradas y no deben hacer fallar el escaneo.
secret-scan: ## gitleaks sobre los archivos del repositorio
	git ls-files -z | tar --null -T - -cf - | docker run --rm -i --entrypoint sh \
		ghcr.io/gitleaks/gitleaks:v8.21.2 -c 'mkdir /repo && tar -xf - -C /repo && \
		gitleaks dir /repo --config /repo/.gitleaks.toml --redact --no-banner --exit-code 1'

scan: ## VULNMINER sobre los cambios frente a $(BASE_REF), como en el PR
	vulnminer scan . --changed-only --base-ref $(BASE_REF) \
		--format json,html,md --output $(REPORT_DIR) $(SCAN_ARGS)
