# Docker para DevOps · exemplos

Exemplos didáticos de Docker usados nas demos do Módulo 05
da Pós IA para Engenharia Cloud. Cada pasta prepara o ponto de partida de **uma** demo: o estado
em que o projeto está quando o agente de codificação entra em cena.

As pastas são independentes. Você pode clonar o repositório inteiro e subir só a que interessa.
O que parece faltar numa pasta costuma ser exatamente o assunto da demo.

## Os exemplos

| # | Pasta | O que resolve | O que ensina |
|---|---|---|---|
| 01 | [`01-agente-sem-dockerfile`](01-agente-sem-dockerfile) | Empacotar um agente que ainda não tem imagem | Dockerfile: instruções, contexto, `.dockerignore`, `docker build`, `build` no Compose e `USER` não-root |
| 02 | [`02-entrypoint-e-cmd`](02-entrypoint-e-cmd) | Trocar o parâmetro de inicialização do agente sem trocar o executável | ENTRYPOINT e CMD: comando padrão, executável fixo e a combinação dos dois |
| 03 | [`03-estrategias-cache`](03-estrategias-cache) | A mesma alteração reinstala as dependências num Dockerfile e sai do cache no outro | Cache de build: invalidação em cascata e ordem das instruções |
| 04 | [`04-multistage-go`](04-multistage-go) | Imagem de um serviço Go com o compilador dentro | Multi-stage build: só o binário vai para a imagem final |
| 05 | [`05-dockerfile-para-lint`](05-dockerfile-para-lint) | Um Dockerfile que funciona, mas tem problemas, ao lado da versão corrigida | Lint de Dockerfile com Hadolint e o que o lint não pega |
| 06 | [`06-publicar-imagem`](06-publicar-imagem) | Publicar a imagem do agente no Docker Hub | Nome completo da imagem, tag e publicação pela CLI e pelo Compose |
| 07 | [`07-variaveis-de-ambiente`](07-variaveis-de-ambiente) | Rodar a mesma imagem com outra configuração, sem rebuild | `ENV` como valor padrão, arquivo de ambiente no Compose (`env_file`), e variáveis no `environment` com `${VAR}` |
| 08 | [`08-volume-e-bind-mount`](08-volume-e-bind-mount) | A conversa do agente sobreviver ao `down` | Camada de escrita, volume gerenciado e bind mount: o que cada um guarda depois de `stop`, `down` e `down -v` |
| 09 | [`09-drivers-de-rede`](09-drivers-de-rede) | O agente chegar no Postgres em cada driver de rede | Drivers bridge e host: IP próprio, porta publicada, `localhost` e nome de serviço |
| 10 | [`10-limites-de-recurso`](10-limites-de-recurso) | Estourar o limite de CPU e de memória de propósito | Limites de CPU e memória no Compose, throttling, OOM kill (exit 137) e restart policy, num teste de estresse |
| 11 | [`11-sandbox-como-tool`](11-sandbox-como-tool) | O agente executar o código que escreve sem rodá-lo na sua máquina | Sandbox como tool: shell do agente num container sem rede, com limites e removido no fim |
| 12 | [`12-devcontainer-minimo`](12-devcontainer-minimo) | Subir o mesmo ambiente pela Dev Containers CLI e pelo VS Code | Especificação Dev Container: `devcontainer.json` com `image`, `remoteUser` e `customizations` |
| 13 | [`13-devcontainer-compose`](13-devcontainer-compose) | Desenvolver e executar o agente no mesmo projeto Compose | Dev Container com `dockerComposeFile`: `compose.yaml` de execução + overlay de desenvolvimento e `postCreateCommand` |
| 14 | [`14-agente-no-host`](14-agente-no-host) | O agente de codificação, na sua máquina, operar o projeto pelo Dev Container | Scripts de operação (`up`, `test`, `exec`, `down`) e a regra no `CLAUDE.md` que aponta para eles |
| 15 | [`15-agente-no-devcontainer`](15-agente-no-devcontainer) | O agente de codificação trabalhar dentro do Dev Container, em modo autônomo | Scripts de quem está no host (`up`, `agente`, `down`) e de quem está dentro (`test`), login num volume e o que chega ao host pelo projeto montado |
| 16 | [`16-docker-no-devcontainer`](16-docker-no-devcontainer) | O agente usar o Docker de dentro do Dev Container | `docker.sock` do host (Docker outside of Docker), containers irmãos e o caminho do bind resolvido no host |
| 17 | [`17-devcontainer-furado`](17-devcontainer-furado) | Tirar do Dev Container o que expõe o host | Montagem do host e credencial no ambiente, revisadas com o agente de codificação |
| 18 | [`18-agente-em-microvm`](18-agente-em-microvm) | Dar autonomia ao agente num repositório que ninguém revisou | MicroVM com kernel e Docker próprios, rede por política, credencial fora do ambiente e modo clone |

As pastas `01`, `02`, `03`, `05`, `06`, `07`, `08` e `09` usam o mesmo agente: uma central da
plataforma cloud em Streamlit, com triagem e especialistas de FinOps e Capacidade sobre dados
simulados. A `04` é um serviço em Go. A `10` não tem agente: a carga é um script de
teste de estresse. A `11` é um agente que analisa logs, na sua máquina, pelo terminal. As pastas `13`, `16` e `17` usam a mesma central dentro de um Dev Container; a `12` é só o
`devcontainer.json` mínimo. A `14` e a `15` são uma todolist em Flask com Postgres, sem chave de
API na aplicação. A `18` é só o guia de comandos: o projeto dela é um repositório à parte, o
`escala-plantao`.

## Pré-requisitos

- Docker Engine com Compose v2 (`docker compose`)
- Para a pasta `05`: o [Hadolint](https://github.com/hadolint/hadolint)
- Para a pasta `06`: uma conta no [Docker Hub](https://hub.docker.com/)
- Para as pastas `12` a `17`: a Dev Containers CLI (`npm install -g @devcontainers/cli`)
- Para a pasta `11`: uma chave real da Anthropic e o [`uv`](https://docs.astral.sh/uv/)
- Para a pasta `18`: o [Docker Sandboxes](https://docs.docker.com/ai/sandboxes/) (`sbx`)
- Para conversar com o agente: uma chave da API da Anthropic

## Executar uma pasta

```bash
cd 03-estrategias-cache
docker compose up --build
```

Cada `compose.yaml` tem um único serviço, com estas exceções:

- a `03` e a `04` têm dois, independentes, para comparar as imagens;
- a `09` tem o agente e um Postgres, em dois arquivos: `compose.bridge.yaml` e `compose.host.yaml`;
- as `13` a `17` têm a aplicação e um Postgres.

As variáveis ficam direto no `environment` (a `07` usa também o `agente.env`, que é o assunto dela).
A `ANTHROPIC_API_KEY` depende da pasta:

| Pastas | De onde vem a chave |
|---|---|
| `01`, `02`, `03`, `05`, `06` | valor **fictício** no `compose.yaml`. Para conversar, troque só na sua cópia local e nunca faça commit dela |
| `08`, `09`, `13`, `16`, `17` | do shell (`export ANTHROPIC_API_KEY=...`), com um valor **fictício** como padrão |
| `07` | do shell, sem padrão: sem ela, a página fica em branco |
| `11` | do shell, e precisa ser real |
| `04`, `10`, `12`, `14`, `15` | não usam chave |

Com a chave fictícia a interface sobe, mas o agente só responde com uma chave real.

Na `11`, o `compose.yaml` só constrói a imagem do sandbox.

A pasta `01` já vem pronta (`src/Dockerfile`, `.dockerignore` e `compose.yaml` com `build`) e sobe como está: a demo apresenta e percorre esse material.
