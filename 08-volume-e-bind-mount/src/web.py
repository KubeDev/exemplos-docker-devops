"""Interface web. Lista as sessões gravadas no SQLite e remonta a conversa a partir delas; o fluxo está em agente.py."""

import sqlite3
import uuid

import streamlit as st
from langchain.messages import AIMessage, HumanMessage, ToolMessage

from src.agente import IDENTIDADES, NOMES, agent, conexao, responder

AVATARES = {"triagem": "🛎️", "finops": "💰", "capacidade": "📈"}

st.set_page_config(page_title="Central da plataforma", layout="wide")


def sessoes() -> list[str]:
    """Sessões gravadas no banco, a mais recente primeiro."""
    try:
        linhas = conexao.execute(
            "SELECT thread_id FROM checkpoints GROUP BY thread_id ORDER BY MAX(rowid) DESC"
        ).fetchall()
    except sqlite3.OperationalError:  # banco novo: a tabela nasce na primeira sessão
        return []
    return [linha[0] for linha in linhas]


def criar_sessao() -> str:
    """Grava uma sessão vazia no banco: ela aparece no combo antes da primeira pergunta."""
    thread_id = str(uuid.uuid4())
    agent.update_state({"configurable": {"thread_id": thread_id}}, {"messages": []})
    return thread_id


def nova_conversa() -> None:
    st.session_state.thread_id = criar_sessao()


if "thread_id" not in st.session_state:
    gravadas = sessoes()
    st.session_state.thread_id = gravadas[0] if gravadas else criar_sessao()
opcoes = sessoes()
if st.session_state.thread_id not in opcoes:  # o banco foi apagado com a página aberta
    st.session_state.thread_id = opcoes[0] if opcoes else criar_sessao()
    opcoes = sessoes()

config = {"configurable": {"thread_id": st.session_state.thread_id}}
estado = agent.get_state(config).values
mensagens = estado.get("messages", [])
ativo = estado.get("agente_ativo")
identidade = ativo or "triagem"

# A conversa vem inteira do banco: quem respondeu cada mensagem sai das transferências gravadas.
conversa, cadeia, atual = [], ["triagem"], "triagem"
for mensagem in mensagens:
    if isinstance(mensagem, HumanMessage):
        conversa.append(("usuario", mensagem.text))
    elif isinstance(mensagem, ToolMessage) and mensagem.name.startswith("transferir_para_"):
        atual = mensagem.name.removeprefix("transferir_para_")
        cadeia.append(atual)
        conversa.append(("transferencia", f"Transferido para {NOMES[atual]}"))
    elif isinstance(mensagem, AIMessage) and mensagem.text:
        conversa.append((atual, mensagem.text))

with st.sidebar:
    st.header("Sessões gravadas")
    st.selectbox("Sessão", opcoes, key="thread_id", format_func=lambda t: f"Sessão {t}")
    st.button("Nova conversa", on_click=nova_conversa)
    st.caption(f"{len(opcoes)} sessão(ões) em dados/conversas.db")
    st.header("Estado da thread")
    st.metric("agente_ativo", ativo or "vazio")
    st.caption(f"Atende: {NOMES[identidade]}" + ("" if ativo else " (padrão com o campo vazio)"))
    st.subheader("Transferências da thread")
    st.code(" → ".join(NOMES[a] for a in cadeia), language=None, wrap_lines=True)
    st.subheader("Ferramentas visíveis ao modelo")
    for ferramenta in IDENTIDADES[identidade]["ferramentas"]:
        st.code(ferramenta.name, language=None)

st.title("Central da plataforma")

for agente, texto in conversa:
    if agente == "usuario":
        with st.chat_message("user"):
            st.markdown(texto)
    elif agente == "transferencia":
        st.info(texto, icon="🔀")
    else:
        with st.chat_message(NOMES[agente], avatar=AVATARES[agente]):
            st.caption(NOMES[agente])
            st.markdown(texto)

ultimo_turno = []
for mensagem in reversed(mensagens):
    if isinstance(mensagem, HumanMessage):
        break
    ultimo_turno.insert(0, mensagem)

with st.expander("Chamadas de ferramenta do último turno"):
    for mensagem in ultimo_turno:
        if isinstance(mensagem, AIMessage):
            for chamada in mensagem.tool_calls:
                st.code(f"[model] chama {chamada['name']}({chamada['args']})", language=None, wrap_lines=True)
        elif isinstance(mensagem, ToolMessage):
            st.code(f"[{mensagem.name}]\n{mensagem.content}", language=None, wrap_lines=True)

if pergunta := st.chat_input("Pergunte à central"):
    with st.spinner("Atendendo..."):
        responder(pergunta, st.session_state.thread_id)
    st.rerun()
