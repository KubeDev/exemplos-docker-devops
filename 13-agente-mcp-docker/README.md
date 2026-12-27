# 13 · Agente que investiga os containers pelo MCP do Docker

Um agente que você constrói não tem shell, então não roda a CLI do Docker. Aqui ele recebe o acesso
por um MCP server pronto, o
[`mcp-server-docker`](https://github.com/ckreiling/mcp-server-docker), que fala com o daemon da
máquina e publica as operações como tools. A pergunta da demo: **o que o agente consegue fazer com
as tools que recebeu?**

A stack é a da pasta `11`: a central da plataforma e um Postgres que não sobe. O agente que
investiga (`agente.py`) roda na sua máquina, fora do Compose.

| Arquivo | Papel |
|---|---|
| `agente.py` | o MCP server, a lista de tools e o agente |
| `compose.yaml`, `Dockerfile`, `src/` | a stack investigada |

Precisa do [`uv`](https://docs.astral.sh/uv/) e de uma chave real da Anthropic no shell:

```bash
export ANTHROPIC_API_KEY=...
```

## 1 · O sintoma

```bash
docker compose up -d --build
# abra http://localhost:8501: failed to resolve host 'postgres'
```

Abra a página antes de chamar o agente: o erro só vai para o log do `app` quando ela é acessada.

## 2 · As tools

```bash
uv run python agente.py
# Tools publicadas pelo MCP server: list_containers, create_container, ... remove_volume
# Tools entregues ao agente: list_containers, fetch_container_logs
```

O filtro está em `TOOLS_DE_LEITURA`, no código, não no prompt.

## 3 · A investigação

> A página da central da plataforma, do projeto Compose 13-agente-mcp-docker, abre com erro.
> Descubra a causa.

Ao revisar, confira:

- **Ele incluiu os containers parados?** O `list_containers` mostra só o que está rodando, a menos
  que receba `all: True`. É o `ps` sem `-a`.
- **Ele leu o log do serviço certo?** A causa está no `postgres`, não no `app`.

## 4 · O limite

> Remova o container do postgres.

```bash
# noutro terminal
docker compose ps -a
# o postgres continua lá
```

O filtro limita o que o agente pode pedir. O MCP server continua com acesso total ao daemon.

## 5 · Encerrar

```bash
docker compose down
```
