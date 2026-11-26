# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `07`, contraste da aula **Multi-stage Build e Imagem Distroless**.

- O ganho pequeno do multi-stage aqui é o conteúdo: em linguagem interpretada, o interpretador e
  as bibliotecas atravessam o estágio. Não "otimize" para aumentar a diferença.
- A base final é `python:3.12-slim`, e não a distroless Python: ela traz outra versão do Python, e
  as bibliotecas compiladas do `.venv` (pyarrow) quebram.
- Os dois serviços do `compose.yaml` são independentes; não se comunicam.
