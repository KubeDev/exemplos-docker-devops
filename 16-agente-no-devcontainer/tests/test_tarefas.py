"""Testes da todolist. Gravam e leem no Postgres: só passam com o ambiente de pé."""

import pytest

from src.app import app, conectar, criar_tabela

TITULO = "tarefa criada pelo teste"


@pytest.fixture
def cliente():
    criar_tabela()
    yield app.test_client()
    with conectar() as banco:
        banco.execute("DELETE FROM tarefas WHERE titulo = %s", (TITULO,))


def test_tarefa_criada_aparece_na_lista(cliente):
    cliente.post("/tarefas", data={"titulo": TITULO})
    assert TITULO in cliente.get("/").text


def test_tarefa_concluida_aparece_riscada(cliente):
    cliente.post("/tarefas", data={"titulo": TITULO})
    with conectar() as banco:
        (id,) = banco.execute("SELECT id FROM tarefas WHERE titulo = %s", (TITULO,)).fetchone()
    cliente.post(f"/tarefas/{id}/concluir")
    assert f"<s>{TITULO}</s>" in cliente.get("/").text
