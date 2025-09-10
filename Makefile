.PHONY: up down logs api test fmt

# Bring everything up (API + DB)
up:
	docker compose -f infra/docker-compose.yml up --build

# Stop everything
down:
	docker compose -f infra/docker-compose.yml down

# Tail logs
logs:
	docker compose -f infra/docker-compose.yml logs -f --tail=100

# Run API locally with venv (bypasses Docker)
api:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8001 --app-dir backend

# Format code with Ruff
fmt:
	ruff check --fix backend || true

# Run tests with pytest
test:
	pytest -q
