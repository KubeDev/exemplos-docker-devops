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
| `01-agente-sem-dockerfile` | o primeiro Dockerfile (em `src/Dockerfile`) e o `.dockerignore`, ligado ao serviço `app` e executado com Compose ou `docker build` + `docker run` |
| `02-entrypoint-e-cmd` | a mesma imagem em três passos (só CMD, só ENTRYPOINT, os dois), alternando blocos comentados no Dockerfile |
| `03-estrategias-cache` | a mesma alteração de código reinstala as dependências no `Dockerfile.sem-cache` e sai do cache no `Dockerfile` |
| `04-multistage-go` | estágio único × multi-stage (final em Alpine) num serviço Go |
| `05-dockerfile-para-lint` | Hadolint sobre um Dockerfile com problemas e sobre a versão corrigida, e a porta errada que o lint não pega |
| `06-publicar-imagem` | publicar a imagem no Docker Hub com nome completo e tag, pela CLI e pelo Compose |
| `07-variaveis-de-ambiente` | `ENV MODELO` como padrão da imagem, sobrescrito pelo `agente.env` (`env_file` do Compose) na criação do container, e o `environment` com `${MODELO}` vindo do shell |
| `08-volume-e-bind-mount` | a conversa do agente em SQLite (`dados/conversas.db`) na camada de escrita, num volume gerenciado e num bind mount de `./dados`, alternando blocos comentados no `compose.yaml` |
| `09-drivers-de-rede` | o agente e um Postgres numa rede bridge declarada (`compose.bridge.yaml`) e com `network_mode: host` (`compose.host.yaml`), trocando entre `postgres` e `localhost` no endereço do banco com `DB_HOST` |
| `10-assistente-kubernetes` | um assistente somente leitura de Kubernetes que consulta o cluster por um MCP server e grava a conversa num Postgres, sem `compose.yaml`: o compose é o assunto da demo |
| `11-diagnostico` | o agente e um Postgres que sai com código 1 por falta do `POSTGRES_PASSWORD`, diagnosticado pelas fontes do Compose e pelo `docker inspect`, na mão e com o agente de codificação |
| `12-limites-de-recurso` | o `carga.py` estourando o limite de CPU (throttling) e de memória (OOM kill, exit 137) declarado no `compose.yaml`, e o laço da `restart: on-failure:3` |
| `13-agente-mcp-docker` | um agente LangChain, numa página na `8502`, investiga a stack da `11` pelo `mcp-server-docker` em HTTP, tudo no Compose e pode operar o Docker da máquina: recebe todas as tools e recursos |
| `14-sandbox-como-tool` | um agente LangChain no host analisa `logs/app.log` com o `ShellToolMiddleware` e a `DockerExecutionPolicy` |
| `15-devcontainer-minimo` | o `devcontainer.json` só com `image`, subido pela Dev Containers CLI e depois pelo VS Code, com o `onde_estou.py` mostrando host × container |
| `16-devcontainer-compose` | o `compose.yaml` de execução e o overlay `.devcontainer/compose.dev.yaml` redefinindo o `app` |
| `17-agente-no-host` | uma todolist operada pelo agente no host com `scripts/` (`up`, `test`, `exec`, `down`) e a regra no `CLAUDE.md`, partindo do ambiente derrubado |
| `18-agente-no-devcontainer` | a mesma todolist com o agente dentro, em modo autônomo: `up`, `agente` e `down` no host, `test` no container, e o que sobrevive à recriação |
| `19-docker-no-devcontainer` | a feature `docker-outside-of-docker` e o nginx de `carga/`, com o bind `./site` quebrado pelo socket e corrigido com `${LOCAL_WORKSPACE_FOLDER:-..}` |
| `20-devcontainer-furado` | o overlay com `~/.aws-ficticio` montado e chaves AWS de exemplo no `environment`, revisado pelo agente |
| `21-agente-em-microvm` | o guia do Docker Sandboxes em modo clone sobre o repositório `escala-plantao` |

**O estado de partida de cada pasta é intencional.** Não "melhore" uma pasta fora da demo dela:
o problema que ela carrega é o conteúdo da aula.

## Convenções

- Pastas `nn-slug`, numeração densa a partir de `01`, na ordem em que as demos aparecem no curso.
  O número da pasta não é o número da aula. Nas pastas Python, `slug` é o `name` do
  `pyproject.toml`.
- **Cada pasta é autocontida.** Nada é compartilhado entre pastas; código repetido é duplicado,
  não extraído.
- **Um serviço por `compose.yaml`.** A `03` e a `04` têm dois serviços independentes só para
  comparar os builds e as imagens lado a lado. A `09` é a primeira com dois serviços que se
  falam (agente e Postgres), porque a demo de rede depende disso; a `11` repete a dupla para a
  demo de diagnóstico, e a `13` repete a da `11` e soma o agente e o MCP server. A `10` e a `21` não têm compose, e o da `14` só constrói a
  imagem do sandbox. As `16` a `20` têm aplicação e Postgres e somam o overlay
  `.devcontainer/compose.dev.yaml`; a `19` tem ainda o `carga/compose.yaml`, a carga do nginx.
- **Uma demo por pasta.**
- **O `CLAUDE.md` da `17` e da `18` é parte da demo:** só a regra de operação que o agente do aluno
  lê. O contexto de manutenção delas fica na seção abaixo.
- **Sem `.env` e sem `.env.example`.** As variáveis ficam no `environment` do `compose.yaml`, com
  valores fictícios. Única exceção: a `07`, cuja demo é o arquivo de ambiente, usa um
  `agente.env` commitado, também só com valores fictícios. Nenhuma aplicação lê `.env` de dentro
  do container.
- O agente Python usa `uv` (`pyproject.toml` + `uv.lock` + `.python-version`, todos commitados).

## Manutenção das pastas `17` e `18`

- As duas são a mesma todolist (Flask + Postgres, sem chave de API). Só muda onde o agente roda:
  alterou a aplicação numa, altere na outra.
- **Cada pasta tem os seus scripts.** Não unifique com um script que detecta se está dentro ou fora
  do container.
- Os testes gravam e leem no Postgres de propósito: sem `scripts/up`, não passam.
- A `17` não instala o Claude Code no container: o agente usa o login da máquina.
- Na `18`, o login do Claude Code fica no volume `claude-config` (`~/.claude`, com
  `CLAUDE_CONFIG_DIR`). O `docker compose down -v` apaga o login.
- Na `18`, a demo apaga `tests/test_tarefas.py`: o `git restore` só funciona com a pasta commitada.

## Credenciais

**Este repositório é público.** Nenhuma chave real entra em arquivo, imagem ou commit. Para
validar com uma chave real, passe-a só no ambiente do processo e confira o diff antes de
commitar.
