# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `05`, demo da aula **Segredo Fora da Imagem: .dockerignore e Build Secret** (segunda demo).

- O token chega ao build por `ARG`, de propósito: é o estado de partida da demo.
- O índice privado não existe; o `RUN` que usa o token é uma chamada simulada.
- O token é fictício. Nunca coloque um token real no `compose.yaml`.
