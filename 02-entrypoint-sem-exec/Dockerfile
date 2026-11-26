FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py entrypoint.sh ./

RUN useradd --create-home app
USER app

EXPOSE 8000
CMD ["/app/entrypoint.sh"]
