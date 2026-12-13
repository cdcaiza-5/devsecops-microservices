# Contrato entre los microservicios y los workflows de GitHub Actions.
# Los jobs del pipeline solo invocan estos objetivos. Cada objetivo debe
# terminar con un código distinto de 0 cuando falla (fail-closed).
# Responsables y detalles: docs/PLAN_TRABAJO.md

PYTHON   ?= python3
PYTEST   ?= $(PYTHON) -m pytest -q
COMPOSE  ?= docker compose -f services/docker-compose.yml
SERVICES := auth-service catalog-service order-service

.PHONY: install build up down test-unit test-integration test-functional \
	test-api test-authz test-vulnminer scan

install: ## Dependencias de pruebas de todos los servicios
	$(PYTHON) -m pip install -r services/requirements-dev.txt

build: ## Compila el código Python y construye las imágenes
	$(PYTHON) -m compileall -q services
	$(COMPOSE) build

up: ## Levanta los microservicios y espera a que pasen los healthchecks
	$(COMPOSE) up -d --wait

down: ## Detiene los microservicios y borra sus volúmenes
	$(COMPOSE) down -v

test-unit: ## Pruebas unitarias por servicio (sin red ni contenedores)
	@for service in $(SERVICES); do \
		echo "== $$service"; \
		(cd services/$$service && $(PYTEST) tests/unit) || exit 1; \
	done

test-integration: ## Comunicación entre servicios; requiere `make up`
	$(PYTEST) tests/integration

test-functional: ## Flujos completos de usuario; requiere `make up`
	$(PYTEST) tests/functional

test-api: ## Contrato de endpoints (códigos y esquemas); requiere `make up`
	$(PYTEST) tests/api

test-authz: ## Autenticación y autorización; requiere `make up`
	$(PYTEST) tests/authz

test-vulnminer: ## Pruebas del modelo y la CLI de VULNMINER
	cd VULNMINER && $(PYTHON) -m unittest discover -s tests

scan: ## Análisis local de los cambios frente a origin/dev, como en el PR
	vulnminer scan services --changed-only --base-ref origin/dev \
		--format json,html --output reportes
