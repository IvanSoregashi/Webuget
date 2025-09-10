
install:
	uv sync
	pre-commit install

lint:
	uv run ruff check --fix
	uv run ruff format

run:
	uv run uvicorn webuget.main:app --host 0.0.0.0 --port 8000

clean:
	wsl rm -rf __pycache__ */__pycache__ */*/__pycache__ */*/*/__pycache__
	wsl rm -rf .pytest_cache
	wsl rm -rf .ruff_cache
