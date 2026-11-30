FROM python:3.12-slim

RUN pip install --no-cache-dir uv==0.13.10

WORKDIR /app

COPY . .
RUN uv sync --frozen --no-dev

RUN useradd --create-home app
USER app

EXPOSE 8501

# Passo 1: só CMD
CMD ["/app/.venv/bin/streamlit", "run", "src/web.py"]

# Passo 2: só ENTRYPOINT
# ENTRYPOINT ["/app/.venv/bin/streamlit", "run", "src/web.py"]

# Passo 3: ENTRYPOINT + CMD
# ENTRYPOINT ["/app/.venv/bin/streamlit", "run", "src/web.py"]
# CMD ["--theme.base=light"]
