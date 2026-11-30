# Docker para DevOps · exemplos

Exemplos didáticos de Docker usados nas demos do capítulo **Imagens e Dockerfile** do Módulo 05
da Pós IA para Engenharia Cloud. Cada pasta prepara o ponto de partida de **uma** demo: o estado
em que o projeto está quando o agente de codificação entra em cena.

As pastas são independentes. Você pode clonar o repositório inteiro e subir só a que interessa.
O que parece faltar numa pasta costuma ser exatamente o assunto da demo.

## Os exemplos

| # | Pasta | O que resolve | O que ensina |
|---|---|---|---|
| 01 | [`01-agente-sem-dockerfile`](01-agente-sem-dockerfile) | Empacotar um agente que ainda não tem imagem | Dockerfile: instruções, contexto, `docker build`, `build` no Compose e `USER` não-root |
| 02 | [`02-entrypoint-e-cmd`](02-entrypoint-e-cmd) | Trocar o parâmetro de inicialização do agente sem trocar o executável | ENTRYPOINT e CMD: comando padrão, executável fixo e a combinação dos dois |
| 03 | [`03-cache-ordem-ruim`](03-cache-ordem-ruim) | Todo build reinstala as dependências do agente | Cache de build: invalidação em cascata e ordem das instruções |
| 04 | [`04-env-no-contexto`](04-env-no-contexto) | O `.env` do projeto foi parar dentro da imagem | Contexto de build e `.dockerignore` |
| 05 | [`05-token-no-build-arg`](05-token-no-build-arg) | O token usado no build aparece no histórico da imagem | `ARG` não guarda segredo; build secret |
| 06 | [`06-multistage-go`](06-multistage-go) | Imagem de um serviço Go com o compilador dentro | Multi-stage build e imagem distroless |
| 07 | [`07-multistage-agente`](07-multistage-agente) | O mesmo multi-stage aplicado ao agente Python | Por que em linguagem interpretada o ganho é menor |
| 08 | [`08-dockerfile-para-lint`](08-dockerfile-para-lint) | Um Dockerfile que funciona, mas tem problemas | Lint de Dockerfile com Hadolint e o que o lint não pega |
| 09 | [`09-publicar-imagem`](09-publicar-imagem) | Publicar a imagem do agente num registry | Nome completo da imagem, tag e digest |

As pastas `01`, `02`, `03`, `04`, `05`, `07`, `08` e `09` usam o mesmo agente: uma central da
plataforma cloud em Streamlit, com triagem e especialistas de FinOps e Capacidade sobre dados
simulados. A `06` é um serviço em Go.

## Pré-requisitos

- Docker Engine com Compose v2 (`docker compose`)
- Para conversar com o agente: uma chave da API da Anthropic

## Executar uma pasta

```bash
cd 03-cache-ordem-ruim
docker compose up --build
```

Cada `compose.yaml` tem um único serviço (a `06` e a `07` têm dois, independentes, para comparar
as imagens) e traz as variáveis direto no `environment`. A `ANTHROPIC_API_KEY` vem com um valor
**fictício**: a interface sobe, mas o agente só responde com uma chave real. Para conversar, troque
o valor só na sua cópia local e nunca faça commit dela.

A pasta `01` não sobe como está: ela não tem Dockerfile, e criá-lo é a demo.
