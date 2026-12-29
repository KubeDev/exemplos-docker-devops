# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `16`, demo da aula **Docker dentro do Dev Container: docker.sock e Docker in Docker**. É a
`13` com as features do Claude Code e `docker-outside-of-docker`, o `remoteEnv` com `LOCAL_WORKSPACE_FOLDER` e a
pasta `carga/`.

- **O defeito é o estado de partida.** O volume de `carga/compose.yaml` é `./site`, que pelo socket
  é resolvido no host. A correção (`${LOCAL_WORKSPACE_FOLDER:-..}/carga/site`) é o passo da demo;
  deixe a linha quebrada no repositório.
- O `remoteEnv` já vem pronto: a correção fica numa linha só.
- No Docker Desktop o sintoma é `mounts denied` (o caminho `/workspaces/...` não é compartilhado);
  num host Linux, o bind monta vazio e o nginx responde 403. Testado no Docker Desktop: o agente
  sugeriu liberar o caminho no File Sharing, que é a correção errada.
- Só o socket roda. Docker in Docker é só nomeado: o modo privilegiado em profundidade está fora do módulo.
- O nginx usa a porta `8080`, para não colidir com a `8501` herdada pelo `app`.
- A carga fica em `carga/`, com projeto Compose próprio (`carga`): não colide com o do Dev
  Container.
