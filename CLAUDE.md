# Contexto para sessões de IA neste repositório

Este é o repositório de exemplos de Docker do Módulo 05 da Pós IA para Engenharia Cloud. Cada
pasta é o ponto de partida de uma demo, em ordem de uso no curso.

Cada pasta tem seu próprio `CLAUDE.md`. **Leia o da pasta em que estiver trabalhando.** Este
arquivo é só o que vale para o repositório inteiro.

## O código é material de aula

Todo código aqui é lido em sala, projetado numa tela. Não é software de produção.

**Quando simplicidade e robustez colidirem, vence a simplicidade.** Cada linha a mais num
Dockerfile ou num `compose.yaml` é uma coisa a mais para explicar antes de chegar ao ponto da
aula.

## Cada pasta prepara uma demo, e só ela

| Pasta | Demo |
|---|---|
| `01-agente-sem-dockerfile` | o primeiro Dockerfile (em `src/Dockerfile`), ligado ao serviço `app` e executado com Compose ou `docker build` + `docker run` |
| `02-entrypoint-e-cmd` | a mesma imagem em três passos (só CMD, só ENTRYPOINT, os dois), alternando blocos comentados no Dockerfile |
| `03-cache-ordem-ruim` | a ordem das instruções faz toda alteração reinstalar as dependências |
| `04-env-no-contexto` | o `.env` vai para dentro da imagem pelo contexto de build |
| `05-token-no-build-arg` | um token de build fica gravado no histórico da imagem |
| `06-multistage-go` | estágio único × multi-stage com distroless num serviço Go |
| `07-multistage-agente` | o mesmo multi-stage no agente Python, para contraste |
| `08-dockerfile-para-lint` | Hadolint sobre um Dockerfile com problemas, e o que ele não pega |
| `09-publicar-imagem` | publicar a imagem com nome completo, tag e digest |

**O estado de partida de cada pasta é intencional.** Não "melhore" uma pasta fora da demo dela:
o problema que ela carrega é o conteúdo da aula.

## Convenções

- Pastas `nn-slug`, numeração densa a partir de `01`, na ordem em que as demos aparecem no curso.
  O número da pasta não é o número da aula. Nas pastas Python, `slug` é o `name` do
  `pyproject.toml`.
- **Cada pasta é autocontida.** Nada é compartilhado entre pastas; código repetido é duplicado,
  não extraído.
- **Um serviço por `compose.yaml`.** Banco, Ollama, MCP server e comunicação entre serviços ficam
  para os capítulos seguintes. A `06` e a `07` têm dois serviços independentes só para comparar as
  imagens lado a lado.
- **Sem `.env` e sem `.env.example`.** As variáveis ficam no `environment` do `compose.yaml`, com
  valores fictícios. A única exceção é a `04`, onde o `.env` fictício é o material da demo.
- O agente Python usa `uv` (`pyproject.toml` + `uv.lock` + `.python-version`, todos commitados).

## Credenciais

**Este repositório é público.** Nenhuma chave real entra em arquivo, imagem ou commit. Para
validar com uma chave real, passe-a só no ambiente do processo e confira o diff antes de
commitar.
