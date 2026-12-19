# 14 · Dev Container com Docker Compose: desenvolvimento e execução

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

Os dois modos são o mesmo projeto Compose (`14-devcontainer-compose`): suba um de cada vez.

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
Claude Code.

## 3 · Agente no host, Dev Container como ambiente

Com o ambiente do passo 2 de pé, peça ao agente de codificação que roda na sua máquina:

> Rode os testes deste projeto dentro do Dev Container, com o devcontainer exec, e me diga o
> resultado. Não instale nada na minha máquina.

Confira: os testes passam e a pasta não ganhou `.venv`. O agente continua no host: um comando
que ele rode sem o `devcontainer exec` acontece na sua máquina.

## 4 · Agente dentro do Dev Container, em modo autônomo

```bash
devcontainer exec --workspace-folder . claude --dangerously-skip-permissions
```

Peça, por exemplo:

> Instale o pacote cowsay com sudo apt-get, apague o /etc/motd, crie o arquivo /tmp/marcador e
> apague o arquivo tests/test_ferramentas.py.

Confira no host: o `tests/test_ferramentas.py` sumiu da sua pasta, porque o projeto está montado.
O resto ficou no container:

```bash
git restore tests/test_ferramentas.py
devcontainer up --workspace-folder . --remove-existing-container
devcontainer exec --workspace-folder . bash -c 'ls /usr/games/cowsay /tmp/marcador /etc/motd'
# cowsay e marcador não existem mais; o /etc/motd voltou
docker compose down
```
