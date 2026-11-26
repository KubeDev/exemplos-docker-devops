FROM python:3.12-slim AS build

RUN pip install --no-cache-dir uv==0.13.10

WORKDIR /app

COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen --no-dev --no-install-project

COPY . .
RUN uv sync --frozen --no-dev

FROM python:3.12-slim

WORKDIR /app
COPY --from=build /app /app

RUN useradd --create-home app
USER app

EXPOSE 8501
CMD ["/app/.venv/bin/streamlit", "run", "src/web.py"]
