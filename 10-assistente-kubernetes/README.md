# 10 · Assistente de plataforma para Kubernetes

Um assistente de plataforma que responde perguntas sobre um cluster Kubernetes em linguagem
natural: quais pods estão rodando, em que namespace, o que um deployment tem configurado. Ele é
**somente leitura**: não altera recursos, não consulta Secrets e não revela credenciais.

A interface é um chat em Streamlit. Cada conversa é uma sessão, gravada num Postgres, e as
sessões anteriores podem ser reabertas pela barra lateral.

## Como ele funciona

O assistente não fala com o cluster diretamente. Ele se conecta a um MCP server de Kubernetes por
HTTP (Streamable HTTP), descobre as ferramentas que o server publica e as usa para responder. O
acesso ao cluster é do MCP server, não do assistente.

São três peças:

| Peça | Imagem |
|---|---|
| O assistente (este projeto) | `fabricioveronez/assistente-kubernetes` |
| O MCP server de Kubernetes | `flux159/mcp-server-kubernetes` ([documentação](https://github.com/Flux159/mcp-server-kubernetes)) |
| O banco das conversas | `postgres` ([imagem oficial](https://hub.docker.com/_/postgres)) |

## Configuração do assistente

| Variável | Para quê |
|---|---|
| `ANTHROPIC_API_KEY` | chave da API da Anthropic |
| `MODELO` | modelo usado pelo assistente (opcional) |
| `KUBERNETES_MCP_URL` | endereço do endpoint MCP do server |
| `KUBERNETES_MCP_TOKEN` | token enviado ao MCP server no header `X-MCP-AUTH` |
| `DATABASE_URL` | conexão com o Postgres, no formato `postgresql://usuario:senha@host:porta/banco` |

O código está em `src/`: `app.py` (interface, sessões e o agente), `tools.py` (a conexão com o
MCP server) e `chat.py` (o streaming da resposta).
