FROM python:3.12-slim

RUN pip install --no-cache-dir uv==0.13.10

WORKDIR /app

ARG TOKEN_INDICE
RUN test -n "$TOKEN_INDICE" && echo "Autenticado no índice privado de pacotes"

COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen --no-dev --no-install-project

COPY . .
RUN uv sync --frozen --no-dev

RUN useradd --create-home app
USER app

EXPOSE 8501
CMD ["/app/.venv/bin/streamlit", "run", "src/web.py"]
