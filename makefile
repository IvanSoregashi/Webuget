
install:
	uv sync
	pre-commit install

lint:
	uv run ruff check --fix
	uv run ruff format

run:
	uv run uvicorn main:app --host 0.0.0.0 --port 8000
