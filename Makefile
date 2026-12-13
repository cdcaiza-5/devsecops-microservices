# Contrato entre SecureShop y los workflows de GitHub Actions.
# Los jobs del pipeline solo invocan estos objetivos. Cada objetivo debe
# terminar con un código distinto de 0 cuando falla (fail-closed).

PYTHON   ?= python3
ENV_FILE ?= .env.example
COMPOSE  ?= docker compose --env-file $(ENV_FILE)
# Las pruebas contra el gateway confían en la CA local de `make certs`.
NODE_TEST = NODE_EXTRA_CA_CERTS=credentials/public/ca.crt node --test

.PHONY: install certs build up down test-unit test-integration test-functional \
	test-api test-authz test-vulnminer secret-scan scan

install: ## Dependencias locales de pruebas de Users y Products
	cd ms-users-nestjs && npm ci
	$(PYTHON) -m pip install -r product-service/requirements.txt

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
	COMPOSE="$(COMPOSE)" sh scripts/smoke-test.sh
	node --test api-gateway/tests/rate-limit.integration.test.mjs

test-functional: ## Flujos completos contra el gateway; requiere `make up`
	$(NODE_TEST) 'tests/functional/**/*.test.mjs'

test-api: ## Contrato de endpoints (códigos y esquemas); requiere `make up`
	$(NODE_TEST) 'tests/api/**/*.test.mjs'

test-authz: ## Autenticación y autorización; requiere `make up`
	$(NODE_TEST) 'tests/authz/**/*.test.mjs'

test-vulnminer: ## Pruebas del modelo y la CLI de VULNMINER
	cd VULNMINER && $(PYTHON) -m unittest discover -s tests

secret-scan: ## gitleaks sobre todo el repositorio
	docker run --rm -v "$(CURDIR):/repo" ghcr.io/gitleaks/gitleaks:v8.21.2 \
		dir /repo --config /repo/.gitleaks.toml --redact --no-banner --exit-code 1

scan: ## VULNMINER sobre los cambios frente a origin/dev, como en el PR
	vulnminer scan . --changed-only --base-ref origin/dev \
		--format json,html --output reportes
