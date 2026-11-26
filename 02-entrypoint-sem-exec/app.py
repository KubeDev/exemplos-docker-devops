import os
import socket

from flask import Flask

app = Flask(__name__)


@app.get("/")
def painel():
    with open("/tmp/inicio.txt") as arquivo:
        inicio = arquivo.read().strip()
    return f"""<!doctype html>
<html lang="pt-BR">
  <head><meta charset="utf-8"><title>Painel do serviço</title></head>
  <body style="font-family: sans-serif; margin: 3rem;">
    <h1>Painel do serviço</h1>
    <p>Container: <strong>{socket.gethostname()}</strong></p>
    <p>Ambiente: <strong>{os.environ.get("AMBIENTE", "desconhecido")}</strong></p>
    <p>No ar desde: <strong>{inicio}</strong></p>
  </body>
</html>"""
