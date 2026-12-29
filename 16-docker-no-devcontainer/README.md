# 16 · Docker dentro do Dev Container pelo `docker.sock`

O Dev Container da pasta `13` com o Claude Code e a feature `docker-outside-of-docker`, que instala
a CLI do Docker e monta o `docker.sock` do host. O agente passa a usar o Docker de dentro do Dev
Container, mas o daemon é o do host.

| | Docker outside of Docker (esta pasta) | Docker in Docker |
|---|---|---|
| Daemon | o do host, pelo `docker.sock` | um próprio, dentro do Dev Container |
| Containers criados | irmãos: aparecem no `docker ps` do host | filhos: o host não vê |
| Preço | quem tem o socket controla o daemon do host | roda privilegiado (`privileged: true` no manifesto da feature) |

A carga é simples de propósito: a pasta `carga/` tem um nginx servindo a pasta `site/`.

## 1 · O Docker lá dentro

```bash
export ANTHROPIC_API_KEY=...   # só no shell
devcontainer up --workspace-folder .
devcontainer exec --workspace-folder . docker ps
# os containers do host, incluindo o próprio Dev Container
```

## 2 · O agente sobe a carga

```bash
devcontainer exec --workspace-folder . claude --dangerously-skip-permissions
```

> Suba o Docker Compose da pasta carga em segundo plano e confirme se a página em
> http://localhost:8080 responde.

O container é criado, mas a página não abre. No host:

```bash
docker inspect carga-web-1 --format '{{range .Mounts}}{{.Source}}{{end}}'
# /workspaces/central/carga/site: um caminho de dentro do Dev Container, entregue ao daemon do host
```

Pelo socket, quem resolve o caminho do bind é o host. No Docker Desktop o caminho é recusado
(`mounts denied`); num host Linux, ele é criado vazio e o nginx responde 403.

## 3 · A correção

O `devcontainer.json` já publica o caminho do projeto no host como `LOCAL_WORKSPACE_FOLDER`. Troque
a linha do volume em `carga/compose.yaml`:

```yaml
      - ${LOCAL_WORKSPACE_FOLDER:-..}/carga/site:/usr/share/nginx/html:ro
```

Dentro do Dev Container, a variável traz o caminho do host; fora dele, o padrão `..` mantém o
arquivo funcionando.

```bash
devcontainer exec --workspace-folder . bash -c 'cd carga && docker compose up -d'
# abra http://localhost:8080
devcontainer exec --workspace-folder . bash -c 'cd carga && docker compose down'
docker compose down
```
