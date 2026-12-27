# 16 · Dev Container com Docker Compose: desenvolvimento e execução

A central da plataforma com o Postgres, num projeto que roda de dois jeitos:

| Modo | Arquivos | O serviço `app` |
|---|---|---|
| Execução | `compose.yaml` + `Dockerfile` | roda o Streamlit |
| Desenvolvimento | `compose.yaml` + `.devcontainer/compose.dev.yaml` + `.devcontainer/Dockerfile` | fica de pé com `sleep infinity`, com o projeto montado, para você e o agente trabalharem dentro |

O `devcontainer.json` aponta para os dois arquivos, nessa ordem: o segundo sobrescreve o
primeiro. O overlay redefine o mesmo serviço `app` e traz só o que muda no desenvolvimento.

```json
"dockerComposeFile": ["../compose.yaml", "compose.dev.yaml"],
"service": "app"
```

Os dois modos são o mesmo projeto Compose (`16-devcontainer-compose`): suba um de cada vez.

A chave da Anthropic tem um valor fictício como padrão. Para o agente de codificação e a central
responderem, exporte a chave real no shell antes de subir (`export ANTHROPIC_API_KEY=...`) e
nunca a grave em arquivo.

## 1 · Execução

```bash
docker compose up -d --build
# abra http://localhost:8501
docker compose down
```

## 2 · Desenvolvimento

```bash
devcontainer up --workspace-folder .
docker compose ps
# app e postgres, no mesmo projeto da execução

devcontainer exec --workspace-folder . uv run pytest
devcontainer exec --workspace-folder . uv run streamlit run src/web.py
# a porta 8501 veio herdada do compose.yaml: abra http://localhost:8501
```

O `postCreateCommand` (`uv sync`) instalou as dependências no `/home/vscode/.venv`, fora do
projeto montado: nada aparece na sua pasta. O agente de codificação veio pela feature do
Claude Code. Como operar um projeto com ele é o assunto das pastas `17` (agente no host) e `18`
(agente dentro do Dev Container).

Para encerrar: `docker compose down`.
