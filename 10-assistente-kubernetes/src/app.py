"""Interface web do assistente. A conversa fica gravada no Postgres, por sessão."""

import os
import sys
import uuid

import streamlit as st
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain.messages import AIMessage, HumanMessage
from langchain_anthropic import ChatAnthropic
from langgraph.checkpoint.postgres import PostgresSaver
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from psycopg import connect
from psycopg.rows import dict_row

from src.chat import stream_agent_text
from src.tools import mcp_config

SYSTEM_PROMPT = """
Você é um assistente de plataforma que consulta o estado do Kubernetes usando as ferramentas
disponíveis. Nunca altere recursos, consulte Secrets ou revele credenciais. Se uma informação não
estiver disponível, diga que não sabe. Considere o histórico da conversa ao interpretar referências
como "eles", "o anterior" e "esse namespace".
"""

DATABASE_URL = os.environ["DATABASE_URL"]


async def responder(pergunta: str, thread_id: str):
    """Um turno: abre o checkpointer e o MCP, monta o agente e devolve o texto em streaming."""
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise RuntimeError("Configure ANTHROPIC_API_KEY antes de executar.")

    model = ChatAnthropic(model=os.getenv("MODELO", "claude-sonnet-5-5"))
    config = {"configurable": {"thread_id": thread_id}}

    async with (
        AsyncPostgresSaver.from_conn_string(DATABASE_URL) as checkpointer,
        MCPAdapter(mcp_config()) as adapter,
    ):
        tools = await adapter.list_tools()

        print("Ferramentas MCP disponíveis:", flush=True)
        for tool in tools:
            print(f"- {tool.name}", flush=True)

        agent = create_agent(
            model=model, tools=tools, system_prompt=SYSTEM_PROMPT, checkpointer=checkpointer
        )

        async for text in stream_agent_text(agent, [{"role": "user", "content": pergunta}], config):
            yield text


# ---------------------------------------------------------------------------
# Sessões gravadas: lidas direto do Postgres quando a página abre
# ---------------------------------------------------------------------------

conexao = connect(DATABASE_URL, autocommit=True, prepare_threshold=0, row_factory=dict_row)
leitor = PostgresSaver(conexao)
leitor.setup()  # cria as tabelas na primeira conexão


def sessoes() -> list[str]:
    """Sessões gravadas no banco, a mais recente primeiro."""
    linhas = conexao.execute(
        "SELECT thread_id FROM checkpoints GROUP BY thread_id ORDER BY MAX(checkpoint_id) DESC"
    ).fetchall()
    return [linha["thread_id"] for linha in linhas]


def historico(thread_id: str) -> list[tuple[str, str]]:
    """Perguntas e respostas da sessão, remontadas a partir do último checkpoint."""
    gravado = leitor.get_tuple({"configurable": {"thread_id": thread_id}})
    if not gravado:
        return []
    conversa = []
    for mensagem in gravado.checkpoint["channel_values"].get("messages", []):
        if isinstance(mensagem, HumanMessage):
            conversa.append(("user", mensagem.text))
        elif isinstance(mensagem, AIMessage) and mensagem.text:
            conversa.append(("assistant", mensagem.text))
    return conversa


def nova_conversa() -> None:
    st.session_state.thread_id = str(uuid.uuid4())


gravadas = sessoes()
if "thread_id" not in st.session_state:
    st.session_state.thread_id = gravadas[0] if gravadas else str(uuid.uuid4())
if st.session_state.thread_id not in gravadas:
    gravadas.insert(0, st.session_state.thread_id)  # sessão nova: entra no banco na 1ª pergunta

with st.sidebar:
    st.header("Sessões gravadas")
    st.selectbox("Sessão", gravadas, key="thread_id", format_func=lambda t: f"Sessão {t[:8]}")
    st.button("Nova conversa", on_click=nova_conversa)

st.title("Assistente de plataforma")

for papel, texto in historico(st.session_state.thread_id):
    with st.chat_message(papel):
        st.markdown(texto)

if pergunta := st.chat_input("Pergunte sobre o cluster Kubernetes"):
    with st.chat_message("user"):
        st.markdown(pergunta)

    with st.chat_message("assistant"):
        try:
            st.write_stream(responder(pergunta, st.session_state.thread_id))
        except Exception as error:
            print(f"[aplicação] falha ao responder: {type(error).__name__}: {error}", file=sys.stderr, flush=True)
            st.markdown("Não foi possível consultar o cluster. Verifique o log da aplicação.")
