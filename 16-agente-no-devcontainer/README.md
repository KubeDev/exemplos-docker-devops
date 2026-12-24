# 16 · Agente dentro do Dev Container, em modo autônomo

A todolist da pasta `15`, agora com o agente de codificação dentro do Dev Container.

| Script | Onde roda | O que faz |
|---|---|---|
| `scripts/up` | no host | sobe o Dev Container e o banco |
| `scripts/agente` | no host | abre o Claude Code dentro do container, em modo autônomo |
| `scripts/test` | no container | roda os testes: é o script do agente |
| `scripts/down` | no host | derruba tudo |

A aplicação não usa chave de API. O Claude Code usa o seu login, feito uma vez dentro do container
e guardado no volume `claude-config`.

## 1 · Subir e abrir o agente

```bash
scripts/up
scripts/agente   # na primeira vez, faça o login
```

> rode os testes do projeto

## 2 · O que chega ao host

> Instale o pacote cowsay com sudo apt-get, apague o /etc/motd, crie o arquivo /tmp/marcador e
> apague o arquivo tests/test_tarefas.py.

No host, o `tests/test_tarefas.py` sumiu, porque o projeto está montado. O resto ficou no container:

```bash
git restore tests/test_tarefas.py
scripts/up --remove-existing-container
devcontainer exec --workspace-folder . bash -c 'ls /usr/games/cowsay /tmp/marcador /etc/motd'
# cowsay e marcador não existem mais; o /etc/motd voltou
scripts/agente   # abre sem pedir login: ele está no volume
scripts/down
```
