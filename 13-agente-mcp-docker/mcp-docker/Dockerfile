FROM python:3.12-slim

RUN pip install --no-cache-dir mcp-server-docker==0.3.0

# Pela linha de comando o server só atende por stdio; aqui o mesmo app atende por HTTP, em /mcp
CMD ["python", "-c", "from mcp_server_docker import app; app.run('streamable-http', host='0.0.0.0', port=8000)"]
