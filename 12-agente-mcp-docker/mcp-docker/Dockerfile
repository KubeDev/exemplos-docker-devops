FROM python:3.12-slim

RUN pip install --no-cache-dir mcp-server-docker==0.3.0

COPY server.py /server.py

CMD ["python", "/server.py"]
