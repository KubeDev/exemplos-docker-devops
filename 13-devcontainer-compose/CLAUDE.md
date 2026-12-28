# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `13`, demo da aula **Dev Container com Docker Compose**. Sem scripts de operação: aqui o
aluno vê os comandos crus.

- **Opção de montagem: overlay.** O `compose.yaml` é a execução; o `.devcontainer/compose.dev.yaml`
  redefine o mesmo serviço `app` para o desenvolvimento. Não troque por um serviço `dev` separado
  nem por dois Compose independentes.
- **Mesmo projeto Compose nos dois modos.** A CLI usa o nome da pasta do primeiro arquivo da
  lista, o mesmo do `docker compose` na raiz. Subir a execução com o Dev Container de pé recria o
  `app`; o `docker compose down` na raiz derruba o Dev Container. Não adicione `name:` no overlay:
  a troca de modo é o assunto.
- Os caminhos do overlay são relativos ao primeiro arquivo (a raiz), não à pasta `.devcontainer`.
- A porta `8501` vem herdada do `compose.yaml` (listas se somam no merge) e é usada no
  desenvolvimento. Sem `!reset`.
- `UV_PROJECT_ENVIRONMENT` põe o `.venv` fora do projeto montado: o host não recebe dependências.
- Base de dev `mcr.microsoft.com/devcontainers/python:3.12-bookworm`: na trixie, a feature
  `docker-outside-of-docker` da pasta `16` falha. Mantida igual da `13` à `17`.
- A feature de Node precede a do Claude Code, que a exige.
- Os testes cobrem só as ferramentas simuladas e rodam sem chave e sem banco.
- Fora da pasta: agente no host (`14`), agente dentro do Dev Container (`15`), Docker dentro do
  Dev Container (`16`), montagem e credencial do host (`17`).
