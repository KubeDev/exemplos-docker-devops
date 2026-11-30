FROM python:latest

RUN pip install uv

WORKDIR /app

COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen --no-dev --no-install-project

ADD . /app
RUN uv sync --frozen --no-dev

EXPOSE 8501
CMD /app/.venv/bin/streamlit run src/web.py
