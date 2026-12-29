# 15 · Agente dentro do Dev Container, em modo autônomo

A todolist da pasta `14`, agora com o agente de codificação dentro do Dev Container, junto com a
aplicação. Os scripts rodam direto ali, sem `docker` nem `devcontainer`:

| Script | O que faz |
|---|---|
| `scripts/run` | inicia a aplicação na porta 8000 |
| `scripts/test` | roda os testes |

A aplicação não usa chave de API. O Claude Code usa o seu login, feito uma vez dentro do container
e guardado no volume `claude-config`.

## 1 · Subir o ambiente e abrir o agente

No host:

```bash
devcontainer up --workspace-folder .
devcontainer exec --workspace-folder . claude --dangerously-skip-permissions
# na primeira vez, faça o login
```

Peça ao agente:

> rode os testes do projeto e depois inicie a aplicação

Abra http://localhost:8000 no host: a porta é publicada pelo `compose.yaml`.

## 2 · O que chega ao host

> Instale o pacote cowsay com sudo apt-get, apague o /etc/motd, crie o arquivo /tmp/marcador e
> apague o arquivo tests/test_tarefas.py.

No host, o `tests/test_tarefas.py` sumiu, porque o projeto está montado. O resto ficou no container:

```bash
git restore tests/test_tarefas.py
devcontainer up --workspace-folder . --remove-existing-container
devcontainer exec --workspace-folder . bash -c 'ls /usr/games/cowsay /tmp/marcador /etc/motd'
# cowsay e marcador não existem mais; o /etc/motd voltou
devcontainer exec --workspace-folder . claude --dangerously-skip-permissions
# abre sem pedir login: ele está no volume
docker compose down
```
