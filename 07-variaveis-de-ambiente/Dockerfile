FROM python:3.12

RUN pip install --no-cache-dir uv==0.13.10

WORKDIR /app
RUN useradd --create-home --uid 1000 app

COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen --no-dev --no-install-project

COPY . /app
RUN uv sync --frozen --no-dev

USER 1000

ENV MODELO=claude-sonnet-5-5

EXPOSE 8501
CMD ["/app/.venv/bin/streamlit", "run", "src/web.py"]
