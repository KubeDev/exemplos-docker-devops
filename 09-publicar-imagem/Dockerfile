FROM python:3.12-slim

RUN pip install --no-cache-dir uv==0.13.10

WORKDIR /app

COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen --no-dev --no-install-project

COPY . .
RUN uv sync --frozen --no-dev

ARG VERSAO=1.0.0
LABEL org.opencontainers.image.version=$VERSAO

RUN useradd --create-home app
USER app

EXPOSE 8501
CMD ["/app/.venv/bin/streamlit", "run", "src/web.py"]
