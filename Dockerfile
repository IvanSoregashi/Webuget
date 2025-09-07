FROM astral/uv:python3.13-trixie-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

WORKDIR /app

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-dev

ENV PATH="/app/.venv/bin:$PATH"

COPY . .

EXPOSE 80

CMD ["uvicorn", "webuget.main:app", "--host", "0.0.0.0", "--port", "80"]