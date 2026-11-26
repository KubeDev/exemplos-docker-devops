# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `04`, demo da aula **Segredo Fora da Imagem: .dockerignore e Build Secret** (primeira demo).

- O `.env` tem chave fictícia e é versionado de propósito (exceção no `.gitignore` da raiz). Nunca
  coloque uma chave real nele.
- O `app.log` é um arquivo irrelevante para a aplicação, de propósito.
- Sem `.dockerignore`: é o estado de partida da demo.
- O agente lê o `.env` com `load_dotenv()`; não remova.
