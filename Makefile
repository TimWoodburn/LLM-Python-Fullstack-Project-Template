.PHONY: setup up down test quality clean

setup: ## Initialize environment (Zero-Host)
	docker compose --profile toolkit run --rm setup

reset: ## Force-clear project state (containers & volumes)
	docker compose --profile toolkit run --rm toolkit python utilities/reset_project.py
	docker compose --profile dev --profile test --profile e2e --profile quality --profile toolkit down --volumes --remove-orphans

up:
	docker compose --profile dev up --build -d

down:
	docker compose --profile dev --profile test --profile e2e --profile quality --profile toolkit down

test:
	docker compose --profile test run --rm tester
	docker compose --profile dev run --rm frontend npm run test

e2e: ## Run end-to-end tests
	docker compose --profile e2e up --abort-on-container-exit --exit-code-from playwright

quality:
	docker compose --profile quality run --rm quality

clean: down
	docker system prune -f
	docker volume prune -f
