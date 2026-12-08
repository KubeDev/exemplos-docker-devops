# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `07`, demo da aula **Variáveis de Ambiente e Parametrização**. O `ENV` do `Dockerfile` é o
valor padrão da imagem; o arquivo de ambiente sobrescreve na criação do container, pela CLI
(`docker run --env-file`) e pelo Compose (`env_file`); o `environment` declara as variáveis no
`compose.yaml`, com valor interpolado (`${VAR}`).

- O `Dockerfile` é o da pasta `06` com uma linha a mais: `ENV MODELO=claude-sonnet-5-5`.
- O `agente.env` é a exceção à regra "sem `.env`" da raiz: commitado, só com valores fictícios
  (`MODELO` e a chave). O nome não é `.env` de propósito: o `.env` do projeto é o arquivo de
  interpolação do Compose, outro papel.
- O `MODELO: ${MODELO}` vem comentado no `compose.yaml`: descomentar é um passo da demo (sem
  `MODELO` no shell o valor fica vazio e vence o `env_file`). Não acrescente padrão `:-`.
- O valor da interpolação vem do shell (`MODELO=... docker compose ...`). A pasta não tem `.env`.
- O `.dockerignore` tem `*.env`: o arquivo de ambiente nunca entra na imagem.
- A variável da demo é `MODELO`, que o `src/agente.py` já lê.
- Fora da pasta: `secrets` do Compose, `docker compose --env-file` e a precedência completa.
