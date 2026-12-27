"""Agente que investiga os containers da máquina pelo MCP server do Docker."""

import asyncio
import os
import warnings

from langchain_core._api import LangChainBetaWarning

warnings.filterwarnings("ignore", category=LangChainBetaWarning)  # langchain.mcp está em beta

from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain.messages import AIMessage, HumanMessage
from langchain_anthropic import ChatAnthropic
from langgraph.checkpoint.memory import InMemorySaver

# ---------------------------------------------------------------------------
# 1. O MCP server: um processo local, conectado ao daemon desta máquina
# ---------------------------------------------------------------------------

MCP_SERVERS = {
    "mcpServers": {
        "docker": {
            "command": "uvx",
            "args": ["mcp-server-docker==0.3.0"],
        }
    }
}

# ---------------------------------------------------------------------------
# 2. As tools que o agente recebe: só leitura
# ---------------------------------------------------------------------------

TOOLS_DE_LEITURA = ["list_containers", "fetch_container_logs"]

# ---------------------------------------------------------------------------
# 3. O agente
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """
Você investiga problemas em containers Docker desta máquina usando as ferramentas disponíveis.
Responda em português, com a causa e a evidência que a sustenta. Se não tiver uma ferramenta para
o que foi pedido, diga que não consegue fazer.
"""


async def main() -> None:
    async with MCPAdapter(MCP_SERVERS) as adapter:
        publicadas = await adapter.list_tools()
        entregues = [tool for tool in publicadas if tool.name in TOOLS_DE_LEITURA]

        print("Tools publicadas pelo MCP server:", ", ".join(tool.name for tool in publicadas))
        print("Tools entregues ao agente:", ", ".join(tool.name for tool in entregues))

        agent = create_agent(
            model=ChatAnthropic(model=os.getenv("MODELO", "claude-sonnet-5-5")),
            tools=entregues,
            system_prompt=SYSTEM_PROMPT,
            checkpointer=InMemorySaver(),
        )
        await conversar(agent)


# ---------------------------------------------------------------------------
# 4. A conversa no terminal: mostra cada chamada de tool e a resposta
# ---------------------------------------------------------------------------


async def conversar(agent) -> None:
    config = {"configurable": {"thread_id": "terminal"}}
    while pergunta := input("\nVocê (Enter vazio encerra): ").strip():
        entrada = {"messages": [HumanMessage(content=pergunta)]}
        async for passo in agent.astream(entrada, config, stream_mode="updates"):
            for atualizacao in passo.values():
                for mensagem in (atualizacao or {}).get("messages", []):
                    if isinstance(mensagem, AIMessage):
                        if mensagem.text:
                            print(f"\nAgente: {mensagem.text}")
                        for chamada in mensagem.tool_calls:
                            print(f"\n[tool] {chamada['name']} {chamada['args']}")


if __name__ == "__main__":
    asyncio.run(main())
