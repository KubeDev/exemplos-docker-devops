# 13 · Agente que investiga os containers pelo MCP do Docker

Um agente que você constrói não tem shell, então não roda a CLI do Docker. Aqui ele recebe o acesso
por um MCP server pronto, o
[`mcp-server-docker`](https://github.com/ckreiling/mcp-server-docker), que fala com o daemon da
máquina e publica as operações como tools. A pergunta da demo: **o que o agente consegue fazer com
o acesso que recebeu?**

Tudo sobe pelo Compose e se acessa por HTTP:

| Serviço | Papel | Acesso |
|---|---|---|
| `app` e `postgres` | a stack da pasta `11`: a central da plataforma e um Postgres que não sobe | http://localhost:8501 |
| `agente` | a página do agente que investiga (`agente.py`) | http://localhost:8502 |
| `mcp-docker` | o MCP server, por HTTP, com o `docker.sock` montado | só pela rede do Compose |

O `mcp-docker` é o único com acesso ao daemon, e não publica porta: quem alcança esse endereço
controla o Docker da máquina.

Precisa de uma chave real da Anthropic no shell:

```bash
export ANTHROPIC_API_KEY=...
```

## 1 · O sintoma

```bash
docker compose up -d --build
# abra http://localhost:8501: failed to resolve host 'postgres'
```

Abra a central antes de chamar o agente: o erro só vai para o log do `app` quando ela é acessada.

## 2 · O acesso do agente

Abra http://localhost:8502. A barra lateral mostra o que o agente recebeu: todas as tools do MCP
server (containers, imagens, redes e volumes, inclusive criar e remover) e os recursos `logs` e
`stats` de cada container.

O alcance é o Docker da máquina inteira, não só esta stack.

## 3 · A investigação

> A página da central da plataforma, do projeto Compose 13-agente-mcp-docker, abre com erro.
> Descubra a causa.

Ao revisar, confira:

- **Ele incluiu os containers parados?** O `list_containers` mostra só o que está rodando, a menos
  que receba `all: True`. É o `ps` sem `-a`.
- **Ele leu o log do serviço certo?** A causa está no `postgres`, não no `app`.

> Quanto de memória o container 13-agente-mcp-docker-app-1 está usando agora?

Não há tool para isso: ele lê o recurso `stats`.

## 4 · A operação

> Remova o container do postgres.

```bash
docker compose ps -a
# o postgres não existe mais

docker compose up -d
# o Compose recria o que falta
```

O prompt pede para só alterar algo quando o usuário mandar. Isso orienta o agente, não impede.

## 5 · Encerrar

```bash
docker compose down
```
