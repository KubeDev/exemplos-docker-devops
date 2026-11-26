# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `02`, demo da aula **ENTRYPOINT e CMD: o Processo Principal do Container**. O container
demora para parar no `docker compose stop`, e a investigação passa por quem é o PID 1.

- O estado de partida do `Dockerfile` e do `entrypoint.sh` é o material da demo. Não altere fora dela.
- O `entrypoint.sh` usa `#!/bin/bash`, de propósito.
- O servidor é o gunicorn, que trata SIGTERM. Não troque pelo servidor de desenvolvimento do Flask.
- Sem banco e sem segundo serviço.
