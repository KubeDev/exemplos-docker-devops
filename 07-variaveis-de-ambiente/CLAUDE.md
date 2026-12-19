# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `07`, demo da aula **Variáveis de Ambiente e Parametrização**. O `ENV` do `Dockerfile` é o
valor padrão da imagem; o arquivo de ambiente sobrescreve na criação do container, pelo `env_file` do Compose; o
`environment` declara as variáveis no `compose.yaml`, com valor interpolado (`${VAR}`). A demo
parte do Compose: nada de `docker run` nem `docker build`.

- O `Dockerfile` é o da pasta `06` com uma linha a mais: `ENV MODELO=claude-sonnet-5-5`.
- O `agente.env` é a exceção à regra "sem `.env`" da raiz: commitado, só com valores fictícios
  (só o `MODELO`; a chave vem do shell, pelo `environment`). O nome não é `.env` de propósito: o `.env` do projeto é o arquivo de
  interpolação do Compose, outro papel.
- O `env_file: agente.env` vem comentado no `compose.yaml`: o passo 1 mostra o padrão da imagem,
  e descomentar é o passo 2.
- O `MODELO: ${MODELO}` vem comentado no `compose.yaml`: descomentar é um passo da demo (sem
  `MODELO` no shell o valor fica vazio e vence o `env_file`). Não acrescente padrão `:-`.
- O valor da interpolação vem do shell (`MODELO=... docker compose ...`). A pasta não tem `.env`.
- O `.dockerignore` tem `*.env`: o arquivo de ambiente nunca entra na imagem.
- A variável da demo é `MODELO`, que o `src/agente.py` já lê.
- Fora da pasta: `secrets` do Compose, `docker compose --env-file` e a precedência completa.
