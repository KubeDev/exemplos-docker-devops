# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `06`, demo da aula **Registry e Docker Hub: Nomenclatura, Tag e Publicação**.

- O `Dockerfile` é cópia do `Dockerfile.corrigido` da pasta `05`: a imagem publicada é a que
  passou limpa no lint. Não carrega defeito.
- O `compose.yaml` tem a linha `image:` comentada. Descomentar é o único ajuste da demo; o resto
  são os comandos prontos do `README.md`.
- Dois fluxos de publicação: CLI (`docker build`, `docker tag`, `docker push`) e Compose
  (`image` + `docker compose push`). Registry: só o Docker Hub.
- O build do Compose gera outra imagem (labels `com.docker.compose.*`): o push dele na `1.0.0`
  move a tag, e a `1.0` fica na imagem do fluxo da CLI.
- Digest e multi-arquitetura estão fora da aula.
