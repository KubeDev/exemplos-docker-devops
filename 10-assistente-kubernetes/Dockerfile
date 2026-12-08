FROM python:3.12

RUN pip install --no-cache-dir uv==0.13.10

WORKDIR /app
RUN useradd --create-home --uid 1000 app

COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen --no-dev --no-install-project

COPY . /app
RUN uv sync --frozen --no-dev

ENV STREAMLIT_SERVER_HEADLESS=true \
    STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

USER 1000

EXPOSE 8501
CMD ["/app/.venv/bin/streamlit", "run", "src/app.py"]
