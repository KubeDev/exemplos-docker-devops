# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `03`, demo da aula **Cache de Build: Invalidação em Cascata e Ordem das Instruções**.

- A ordem das instruções do `Dockerfile` é o material da demo. Não altere fora dela.
- Sem `.dockerignore` (é o assunto da pasta `04`) e sem cache mount.
- As dependências pesadas (Streamlit, pyarrow, pandas) são o que deixa a reinstalação visível na tela.
