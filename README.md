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
| 07 | [`07-variaveis-de-ambiente`](07-variaveis-de-ambiente) | Rodar a mesma imagem com outra configuração, sem rebuild | `ENV` como valor padrão, arquivo de ambiente pela CLI (`--env-file`) e pelo Compose (`env_file`), e variáveis no `environment` com `${VAR}` |
| 08 | [`08-volume-e-bind-mount`](08-volume-e-bind-mount) | A conversa do agente sobreviver ao `down` | Camada de escrita, volume gerenciado e bind mount: o que cada um guarda depois de `stop`, `down` e `down -v` |
| 09 | [`09-drivers-de-rede`](09-drivers-de-rede) | O agente chegar no Postgres em cada driver de rede | Drivers bridge e host: IP próprio, porta publicada, `localhost` e nome de serviço |
| 10 | [`10-assistente-kubernetes`](10-assistente-kubernetes) | Colocar de pé um assistente de Kubernetes que você não escreveu | Compose de uma stack com vários serviços, gerado com o agente de codificação |

As pastas `01`, `02`, `03`, `05`, `06`, `07`, `08` e `09` usam o mesmo agente: uma central da
plataforma cloud em Streamlit, com triagem e especialistas de FinOps e Capacidade sobre dados
simulados. A `04` é um serviço em Go. A `10` é outro agente: um assistente somente leitura que
consulta um cluster Kubernetes por um MCP server.

## Pré-requisitos

- Docker Engine com Compose v2 (`docker compose`)
- Para conversar com o agente: uma chave da API da Anthropic

## Executar uma pasta

```bash
cd 03-estrategias-cache
docker compose up --build
```

Cada `compose.yaml` tem um único serviço (a `03` e a `04` têm dois, independentes, para
comparar as imagens; a `09` tem o agente e um Postgres, em dois arquivos: `compose.bridge.yaml` e `compose.host.yaml`) e traz as variáveis direto no `environment` (a `07` usa também o `agente.env`, que é o assunto dela; a `07` e a `08` leem a chave do shell). A `ANTHROPIC_API_KEY` vem com um valor
**fictício**: a interface sobe, mas o agente só responde com uma chave real. Para conversar, troque
o valor só na sua cópia local e nunca faça commit dela.

A `10` não tem `compose.yaml`: criá-lo é a demo.

A pasta `01` já vem pronta (`src/Dockerfile`, `.dockerignore` e `compose.yaml` com `build`) e sobe como está: a demo apresenta e percorre esse material.
