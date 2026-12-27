"""Agente que investiga os containers da máquina pelo MCP server do Docker, numa página web."""

import asyncio
import os
import warnings

from langchain_core._api import LangChainBetaWarning

warnings.filterwarnings("ignore", category=LangChainBetaWarning)  # langchain.mcp está em beta

import streamlit as st
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain.messages import AIMessage, HumanMessage, ToolMessage
from langchain_anthropic import ChatAnthropic

# ---------------------------------------------------------------------------
# 1. O MCP server: outro container, acessado por HTTP. Só ele fala com o daemon
# ---------------------------------------------------------------------------

MCP_URL = os.environ["DOCKER_MCP_URL"]

# ---------------------------------------------------------------------------
# 2. As tools que o agente recebe: só leitura
# ---------------------------------------------------------------------------

TOOLS_DE_LEITURA = ["list_containers", "fetch_container_logs"]


async def nomes_das_tools() -> list[str]:
    async with MCPAdapter(MCP_URL) as adapter:
        return [tool.name for tool in await adapter.list_tools()]


# ---------------------------------------------------------------------------
# 3. O agente: um turno da conversa
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """
Você investiga problemas em containers Docker desta máquina usando as ferramentas disponíveis.
Responda em português, com a causa e a evidência que a sustenta. Se não tiver uma ferramenta para
o que foi pedido, diga que não consegue fazer.
"""


async def responder(conversa: list) -> None:
    async with MCPAdapter(MCP_URL) as adapter:
        publicadas = await adapter.list_tools()
        agent = create_agent(
            model=ChatAnthropic(model=os.getenv("MODELO", "claude-sonnet-5-5")),
            tools=[tool for tool in publicadas if tool.name in TOOLS_DE_LEITURA],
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
    st.session_state.publicadas = asyncio.run(nomes_das_tools())

with st.sidebar:
    st.header("Tools entregues ao agente")
    st.code("\n".join(TOOLS_DE_LEITURA), language=None)
    st.header("Tools publicadas pelo MCP server")
    st.code("\n".join(st.session_state.publicadas), language=None)

for mensagem in st.session_state.conversa:
    mostrar(mensagem)

if pergunta := st.chat_input("O que você quer investigar?"):
    st.session_state.conversa.append(HumanMessage(content=pergunta))
    mostrar(st.session_state.conversa[-1])
    with st.spinner("Investigando..."):
        asyncio.run(responder(st.session_state.conversa))
