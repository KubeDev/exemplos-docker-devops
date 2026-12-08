FROM python:3.12

RUN pip install --no-cache-dir uv==0.13.10

WORKDIR /app
RUN useradd --create-home --uid 1000 app

COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen --no-dev --no-install-project

COPY . /app
RUN uv sync --frozen --no-dev

# Pasta da conversa com dono 1000: o volume gerenciado herda o dono na primeira montagem
RUN mkdir -p /app/dados && chown 1000:1000 /app/dados

USER 1000

EXPOSE 8501
CMD ["/app/.venv/bin/streamlit", "run", "src/web.py"]
