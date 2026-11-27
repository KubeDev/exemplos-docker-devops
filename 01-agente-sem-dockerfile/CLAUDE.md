# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `01`, demo da aula **Dockerfile: Instruções, Contexto e Build**. O agente de codificação
escreve o Dockerfile a partir de um pedido com requisitos, e o aluno revisa cada instrução
contra o pedido.

- **O Dockerfile fica em `src/Dockerfile`**, mas o contexto de build é a raiz da pasta (onde estão
  `pyproject.toml`, `uv.lock` e `.python-version`). Por isso o build usa `-f src/Dockerfile` na CLI
  e `dockerfile: src/Dockerfile` no `compose.yaml`.
- O `.dockerignore` fica na raiz da pasta, ao lado do `compose.yaml`.
- O `compose.yaml` tem o serviço `app` com `build` e `image: agente-sem-dockerfile`, o mesmo nome
  usado no `docker build -t` do README.
- O código em `src/` é encanamento da demo: não é lido em aula.
