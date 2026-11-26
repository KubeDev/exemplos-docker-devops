# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `01`, demo da aula **Dockerfile: Instruções, Contexto e Build**. O agente de codificação
escreve o Dockerfile do zero a partir de um pedido com requisitos, e o aluno revisa cada instrução
contra o pedido.

- **Sem Dockerfile e sem `.dockerignore`.** O ponto de partida é o projeto que ainda não tem imagem.
- O `compose.yaml` tem o serviço `app` sem `build` e sem `image`.
- O código em `src/` é encanamento da demo: não é lido em aula.
