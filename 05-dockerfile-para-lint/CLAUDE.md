# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `05`, demo da aula **Lint de Dockerfile: Hadolint e Build Checks**.

- O `Dockerfile` é o estado de partida com os problemas plantados. Não corrija.
- O `Dockerfile.corrigido` é a revisão pronta: lint limpo, `USER 1000`. Toda mudança dele liga
  a uma regra do Hadolint, exceto o `USER`, que vem da revisão (o lint não exige).
- Sem `.hadolint.yaml`: a configuração do lint se mostra na documentação do Hadolint, não no exemplo.
- O `compose.yaml` aponta para o `Dockerfile` com problemas (o `Dockerfile.corrigido` comentado),
  para o `docker compose build --check` mostrar o aviso, e publica a porta errada (`8000:8000`)
  com a certa (`8501:8501`) comentada. As duas trocas de comentário são os únicos ajustes
  manuais da demo. A demo parte do Compose: nada de `docker build`.
