FROM python:3.12

RUN pip install --no-cache-dir uv==0.13.10

WORKDIR /app
RUN useradd --create-home --uid 1000 app

# Com as dependências de teste: os testes rodam nesta mesma imagem
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen

COPY . /app

USER 1000

EXPOSE 8000
CMD ["/app/.venv/bin/python", "src/app.py"]
