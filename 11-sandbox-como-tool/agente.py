"""Agente que roda na máquina e executa num container o código que ele mesmo escreve."""

import os
from pathlib import Path

from langchain.agents import create_agent
from langchain.agents.middleware import DockerExecutionPolicy, ShellToolMiddleware
from langchain.messages import AIMessage, HumanMessage, ToolMessage
from langchain_anthropic import ChatAnthropic
from langgraph.checkpoint.memory import InMemorySaver

# ---------------------------------------------------------------------------
# 1. A política de execução: como é o container onde o código roda
# ---------------------------------------------------------------------------

sandbox = DockerExecutionPolicy(
    image="sandbox-analise",  # Python, bash e pandas: sem rede, nada se instala na hora
    network_enabled=False,
    memory_bytes=512 * 1024 * 1024,
    extra_run_args=["--memory-swap=512m"],  # o teto é exatamente o memory_bytes
    cpus="0.5",
    command_timeout=30,
    remove_container_on_exit=True,
)

# ---------------------------------------------------------------------------
# 2. O shell como tool: a única pasta do host montada é a dos logs
# ---------------------------------------------------------------------------

shell = ShellToolMiddleware(
    workspace_root=Path(__file__).parent / "logs",
    execution_policy=sandbox,
)

# ---------------------------------------------------------------------------
# 3. O agente: roda aqui fora, com o estado e a chave da API
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """
Você executa código Python e comandos de shell, e analisa logs de aplicação. O shell abre na pasta
dos logs, num container com Python e pandas. Quando a tarefa pedir código, escreva um script Python em
/tmp e execute. Não altere o app.log. Só grave na pasta dos logs quando o usuário pedir. Responda em
português, de forma curta.
"""

agent = create_agent(
    model=ChatAnthropic(model=os.getenv("MODELO", "claude-sonnet-5-5")),
    middleware=[shell],
    system_prompt=SYSTEM_PROMPT,
    checkpointer=InMemorySaver(),
)

# ---------------------------------------------------------------------------
# 4. A conversa no terminal: mostra cada comando, a saída e a resposta
# ---------------------------------------------------------------------------


def conversar() -> None:
    config = {"configurable": {"thread_id": "terminal"}}
    while pergunta := input("\nVocê (Enter vazio encerra): ").strip():
        entrada = {"messages": [HumanMessage(content=pergunta)]}
        for passo in agent.stream(entrada, config, stream_mode="updates"):
            for atualizacao in passo.values():
                for mensagem in (atualizacao or {}).get("messages", []):
                    if isinstance(mensagem, ToolMessage):
                        print(f"\n[saída]\n{mensagem.text}")
                    elif isinstance(mensagem, AIMessage):
                        if mensagem.text:
                            print(f"\nAgente: {mensagem.text}")
                        for chamada in mensagem.tool_calls:
                            print(f"\n[shell]\n{chamada['args'].get('command', chamada['args'])}")


if __name__ == "__main__":
    conversar()
