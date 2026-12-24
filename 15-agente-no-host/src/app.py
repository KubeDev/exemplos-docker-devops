"""Todolist: lista, cria e conclui tarefas gravadas no Postgres."""

import os

import psycopg
from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)

PAGINA = """
<!doctype html>
<title>Todolist</title>
<h1>Todolist</h1>
<form method="post" action="/tarefas">
  <input name="titulo" placeholder="Nova tarefa" required>
  <button>Adicionar</button>
</form>
<ul>
{% for id, titulo, concluida in tarefas %}
  <li>
    {% if concluida %}
      <s>{{ titulo }}</s>
    {% else %}
      {{ titulo }}
      <form method="post" action="/tarefas/{{ id }}/concluir" style="display: inline">
        <button>Concluir</button>
      </form>
    {% endif %}
  </li>
{% endfor %}
</ul>
"""


def conectar():
    return psycopg.connect(os.environ["DATABASE_URL"])


def criar_tabela():
    with conectar() as banco:
        banco.execute("""
            CREATE TABLE IF NOT EXISTS tarefas (
                id SERIAL PRIMARY KEY,
                titulo TEXT NOT NULL,
                concluida BOOLEAN NOT NULL DEFAULT FALSE
            )
        """)


@app.get("/")
def listar():
    with conectar() as banco:
        tarefas = banco.execute("SELECT id, titulo, concluida FROM tarefas ORDER BY id").fetchall()
    return render_template_string(PAGINA, tarefas=tarefas)


@app.post("/tarefas")
def criar():
    with conectar() as banco:
        banco.execute("INSERT INTO tarefas (titulo) VALUES (%s)", (request.form["titulo"],))
    return redirect("/")


@app.post("/tarefas/<int:id>/concluir")
def concluir(id):
    with conectar() as banco:
        banco.execute("UPDATE tarefas SET concluida = TRUE WHERE id = %s", (id,))
    return redirect("/")


if __name__ == "__main__":
    criar_tabela()
    app.run(host="0.0.0.0", port=8000)
