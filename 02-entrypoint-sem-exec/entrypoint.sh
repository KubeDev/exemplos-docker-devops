#!/bin/bash
echo "Preparando o serviço no ambiente ${AMBIENTE}..."
date -u +"%Y-%m-%d %H:%M:%S UTC" > /tmp/inicio.txt

gunicorn --bind 0.0.0.0:8000 app:app
