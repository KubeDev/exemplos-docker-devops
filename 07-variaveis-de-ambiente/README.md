# 07 · Agente com ENV padrão, arquivo de ambiente e variáveis no Compose

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit, na porta 8501.

A mesma imagem roda com configurações diferentes, sem rebuild. O `MODELO` vem de lugares
diferentes conforme a forma de executar:

| Onde | `MODELO` |
|---|---|
| `ENV` no `Dockerfile` | `claude-sonnet-5-5`, o padrão da imagem |
| `env_file: agente.env` | `claude-haiku-5-5`, comentado no início: o arquivo de ambiente |
| `environment` no `compose.yaml` | `${MODELO}`, comentado no início: o valor do shell |

A chave vem do shell, declarada no `environment`:

```bash
export ANTHROPIC_API_KEY=sua-chave
```

## 1 · Sem arquivo de ambiente: o padrão da imagem

```bash
docker compose up -d --build
docker compose exec app printenv MODELO
# claude-sonnet-5-5
```

## 2 · Arquivo de ambiente no Compose

Descomente a linha `env_file: agente.env` no `compose.yaml`.

```bash
docker compose config
docker compose up -d
docker compose exec app printenv MODELO
# claude-haiku-5-5: a mesma imagem, sem rebuild, com o valor do agente.env
```

## 3 · `MODELO` declarado no `environment`

Descomente a linha `MODELO: ${MODELO}` no `compose.yaml`.

```bash
docker compose up -d
docker compose exec app printenv MODELO
# vazio: sem MODELO no shell, o Compose avisa e passa string vazia,
# que vence o agente.env e o ENV da imagem

MODELO=claude-opus-5-5 docker compose config
MODELO=claude-opus-5-5 docker compose up -d
docker compose exec app printenv MODELO
# claude-opus-5-5: o valor do shell

docker compose down
```

A interface fica em http://localhost:8501. Sem a `ANTHROPIC_API_KEY` no shell, a chave chega
vazia: o container sobe, mas a página fica em branco. Os passos com `printenv` funcionam assim mesmo.
