"""Agente que investiga e opera o Docker da máquina pelo MCP server do Docker, numa página web."""

import asyncio
import os
import warnings

from langchain_core._api import LangChainBetaWarning

warnings.filterwarnings("ignore", category=LangChainBetaWarning)  # langchain.mcp está em beta

import streamlit as st
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain.messages import AIMessage, HumanMessage, ToolMessage
from langchain.tools import tool
from langchain_anthropic import ChatAnthropic

# ---------------------------------------------------------------------------
# 1. O MCP server: outro container, acessado por HTTP. Só ele fala com o daemon
# ---------------------------------------------------------------------------

MCP_URL = os.environ["DOCKER_MCP_URL"]

# ---------------------------------------------------------------------------
# 2. O que o agente recebe: todas as tools e todos os recursos do MCP server
# ---------------------------------------------------------------------------


async def capacidades() -> tuple[list[str], list[str]]:
    """Nomes das tools e endereços dos recursos publicados, para a barra lateral."""
    async with MCPAdapter(MCP_URL) as adapter:
        tools = await adapter.list_tools()
        recursos = await adapter.client.list_resource_templates()
        return [t.name for t in tools], [r.uri_template for r in recursos]


@tool
async def ler_recurso(uri: str) -> str:
    """Lê um recurso do MCP server do Docker: docker://containers/{container_id}/logs ou
    docker://containers/{container_id}/stats (CPU, memória, rede e disco)."""
    async with MCPAdapter(MCP_URL) as adapter:
        try:
            return "\n".join(parte.text for parte in await adapter.client.read_resource(uri))
        except Exception as erro:  # container inexistente: o agente lê o erro e tenta outro
            return f"Falha ao ler {uri}: {erro}"


# ---------------------------------------------------------------------------
# 3. O agente: um turno da conversa
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """
Você investiga e opera o Docker desta máquina usando as ferramentas disponíveis. Numa investigação,
responda com a causa e a evidência que a sustenta. Só altere algo quando o usuário pedir. Responda
em português.
"""


async def responder(conversa: list) -> None:
    async with MCPAdapter(MCP_URL) as adapter:
        agent = create_agent(
            model=ChatAnthropic(model=os.getenv("MODELO", "claude-sonnet-5-5")),
            tools=[*await adapter.list_tools(), ler_recurso],
            system_prompt=SYSTEM_PROMPT,
        )
        async for passo in agent.astream({"messages": list(conversa)}, stream_mode="updates"):
            for atualizacao in passo.values():
                for mensagem in (atualizacao or {}).get("messages", []):
                    conversa.append(mensagem)
                    mostrar(mensagem)


# ---------------------------------------------------------------------------
# 4. A página: a conversa, com cada chamada de tool visível
# ---------------------------------------------------------------------------


def mostrar(mensagem) -> None:
    if isinstance(mensagem, HumanMessage):
        st.chat_message("user").markdown(mensagem.text)
    elif isinstance(mensagem, ToolMessage):
        st.expander(f"Resultado de {mensagem.name}").code(mensagem.text, language=None)
    elif isinstance(mensagem, AIMessage):
        if mensagem.text:
            st.chat_message("assistant").markdown(mensagem.text)
        for chamada in mensagem.tool_calls:
            st.code(f"{chamada['name']} {chamada['args']}", language=None)


st.set_page_config(page_title="Investigador de containers", layout="wide")
st.title("Investigador de containers")

if "conversa" not in st.session_state:
    st.session_state.conversa = []
    st.session_state.tools, st.session_state.recursos = asyncio.run(capacidades())

with st.sidebar:
    st.header("Tools do agente")
    st.code("\n".join(st.session_state.tools), language=None)
    st.header("Recursos do agente")
    st.code("\n".join(st.session_state.recursos), language=None, wrap_lines=True)

for mensagem in st.session_state.conversa:
    mostrar(mensagem)

if pergunta := st.chat_input("O que você quer investigar?"):
    st.session_state.conversa.append(HumanMessage(content=pergunta))
    mostrar(st.session_state.conversa[-1])
    with st.spinner("Investigando..."):
        asyncio.run(responder(st.session_state.conversa))
