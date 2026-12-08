# 09 · A central da plataforma e o Postgres nos drivers bridge e host

O agente é a central da plataforma cloud das pastas anteriores: a triagem transfere a conversa
para os especialistas de FinOps e Capacidade. Agora a conversa fica gravada num Postgres, que
sobe num segundo container. A pergunta da demo: como o agente chega no banco em cada driver de
rede, e o que `localhost` significa lá dentro?

São dois arquivos, executados **um por vez**, com `down` entre eles:

| | `compose.bridge.yaml` | `compose.host.yaml` |
|---|---|---|
| Rede | `rede-agente`, `driver: bridge` | `network_mode: host` |
| Porta da página | publicada com `ports` | abre direto no host, sem `ports` |
| IP próprio | sim, um por container | não |
| Endereço do banco | `postgres` (o nome do serviço) | `localhost` |

O endereço do banco vem do `DATABASE_URL`, com o host em `${DB_HOST:-...}`. Trocar o `DB_HOST`
na linha de comando mostra o outro lado:

| `DB_HOST` | bridge | host |
|---|---|---|
| `postgres` | grava: o DNS da rede resolve o nome do serviço | falha: o nome não resolve |
| `localhost` | falha: `localhost` é o próprio container do agente | grava: `localhost` é o host |

A falha aparece na própria página, como erro de conexão do `psycopg`.

O `depends_on` faz o banco subir antes do agente. O agente só conecta no banco quando a página
é aberta.

A chave da Anthropic tem um valor fictício como padrão: a interface sobe e as sessões são gravadas
sem chave real. Para conversar com o agente, passe a sua pelo shell:

```bash
export ANTHROPIC_API_KEY=sua-chave
```

## 1 · Bridge

```bash
docker compose -f compose.bridge.yaml up -d --build
# abra http://localhost:8501 e clique em "Nova conversa"

docker compose -f compose.bridge.yaml ps
# app: 0.0.0.0:8501->8501/tcp · postgres: 5432/tcp, sem porta publicada

docker network ls
docker network inspect 09-drivers-de-rede_rede-agente
# driver bridge, a sub-rede e os dois containers, cada um com seu IP

docker inspect 09-drivers-de-rede-app-1 --format '{{json .NetworkSettings.Networks}}'
# a rede-agente e o IP do agente

DB_HOST=localhost docker compose -f compose.bridge.yaml up -d
# recarregue a página: Connection refused em 127.0.0.1:5432

docker compose -f compose.bridge.yaml down
```

## 2 · Host

No Docker Desktop, ligue antes **Settings > Resources > Network > Enable host networking**
(versão 4.34 ou mais nova). Sem isso os containers usam a rede da VM do Docker e a página não
abre na sua máquina. No Linux não há nada a ligar.

```bash
docker compose -f compose.host.yaml up -d
# a mesma página abre em http://localhost:8501, sem ports

docker compose -f compose.host.yaml ps
# coluna PORTS vazia nos dois

docker inspect 09-drivers-de-rede-app-1 --format '{{json .NetworkSettings.Networks}}'
# a rede host, com "IPAddress": ""

DB_HOST=postgres docker compose -f compose.host.yaml up -d
# recarregue a página: failed to resolve host 'postgres'

docker compose -f compose.host.yaml down
```

No host, o Postgres ocupa a porta 5432 da máquina e o agente a 8501. Se já houver algo
escutando nelas, o container não sobe.
