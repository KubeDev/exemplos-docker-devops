# 07 · Agente com ENV padrão, arquivo de ambiente e variáveis no Compose

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit, na porta 8501.

A mesma imagem roda com configurações diferentes, sem rebuild. O `MODELO` vem de lugares
diferentes conforme a forma de executar:

| Onde | `MODELO` |
|---|---|
| `ENV` no `Dockerfile` | `claude-sonnet-5-5`, o padrão da imagem |
| `agente.env` | `claude-haiku-5-5`, o arquivo de ambiente |
| `environment` no `compose.yaml` | `${MODELO}`, comentado no início: o valor do shell |

## Build

```bash
docker build -t variaveis-de-ambiente .
```

## 1 · Sem arquivo de ambiente: o padrão da imagem

```bash
docker run --rm variaveis-de-ambiente printenv MODELO
# claude-sonnet-5-5
```

## 2 · Arquivo de ambiente pela CLI

```bash
docker run --rm --env-file agente.env variaveis-de-ambiente printenv MODELO
# claude-haiku-5-5
```

## 3 · Compose: `env_file` e `environment`

O serviço usa o `agente.env` e declara variáveis no `environment`. O `environment` vence o
`env_file`: a chave do arquivo não chega ao container, ela vem do shell.

```bash
export ANTHROPIC_API_KEY=sua-chave
docker compose config
docker compose run --rm app printenv MODELO
# claude-haiku-5-5: o MODELO não está no environment (linha comentada), vale o agente.env
```

## 4 · `MODELO` declarado no `environment`

Descomente a linha `MODELO: ${MODELO}` no `compose.yaml`.

```bash
docker compose run --rm app printenv MODELO
# vazio: sem MODELO no shell, o Compose avisa e passa string vazia,
# que vence o agente.env e o ENV da imagem

MODELO=claude-opus-5-5 docker compose config
MODELO=claude-opus-5-5 docker compose run --rm app printenv MODELO
# claude-opus-5-5: o valor do shell
```

## 5 · Imagem × container

```bash
MODELO=claude-opus-5-5 docker compose up -d
docker image inspect variaveis-de-ambiente --format '{{json .Config.Env}}'
docker inspect $(docker compose ps -q app) --format '{{json .Config.Env}}'
docker compose down
```

A interface fica em http://localhost:8501. A imagem continua com o padrão; o container ficou
com o valor da execução.

A `ANTHROPIC_API_KEY` do `agente.env` é fictícia e só vale pela CLI. No Compose, sem a variável no
shell, a chave chega vazia: a interface sobe, mas o agente não responde.
