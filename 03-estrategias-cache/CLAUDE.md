# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `03`, demo da aula **Cache de Build: Invalidação em Cascata e Ordem das Instruções**.

- Os dois Dockerfiles são o material da demo. A única diferença entre eles é a ordem das
  instruções; o conteúdo final da imagem é o mesmo. Não altere um sem o outro.
- O `Dockerfile.sem-cache` é idêntico em ordem ao da pasta `02`.
- O `--no-install-project` do primeiro `uv sync` do `Dockerfile` é obrigatório: o projeto usa
  hatchling e precisa do `src/` e do `README.md`, que só chegam no `COPY . .`.
- Sem `.dockerignore` (é o assunto da pasta `04`), sem cache mount e sem multi-stage.
- As dependências pesadas (Streamlit, pyarrow, pandas) são o que deixa a reinstalação visível na tela.
- Os dois serviços do `compose.yaml` são independentes; na demo, construa um por vez.
