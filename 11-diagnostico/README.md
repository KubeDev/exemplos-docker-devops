# 11 · Diagnóstico de um serviço que sai com erro

O agente é a central da plataforma cloud das pastas anteriores, com a conversa gravada num
Postgres. A stack sobe, mas a página do agente abre com erro. A pergunta da demo: **qual fonte
responde qual pergunta** quando um serviço da stack não funciona?

| Pergunta | Fonte |
|---|---|
| Em que estado está cada serviço, e com que código saiu? | `docker compose ps` |
| O que o processo disse? | `docker compose logs` |
| O que aconteceu, e em que ordem? | `docker compose events` |
| Quanto consome? | `docker compose stats` |
| O que há dentro do container? | `docker compose exec` |
| Como foi configurado e como terminou? | `docker inspect` |

A chave da Anthropic tem um valor fictício como padrão: a interface sobe sem chave real. A demo
não conversa com o modelo.

## 1 · O sintoma

```bash
docker compose up -d --build
# abra http://localhost:8501: failed to resolve host 'postgres'
# parece problema de rede, mas não é
```

## 2 · Com o agente de codificação

Com a stack no estado do passo 1, peça a investigação a um agente de codificação com acesso ao
terminal, por exemplo:

> A página da central da plataforma, que roda com o Docker Compose nesta pasta, abre com erro.
> Investigue pelo Docker Compose e pelo Docker e me diga a causa. Não altere nenhum arquivo.

Ao revisar a resposta, confira:

- **A fonte respondeu a pergunta certa?** O erro na página aponta para a rede; a causa está no
  log do `postgres`, que só aparece depois do `ps -a`. Mexer na rede é seguir a pista falsa.
- **O agente usou fonte que não termina?** `logs -f`, `events` sem `--until` e `stats` sem
  `--no-stream` deixam o comando esperando. A leitura com fim é `logs --tail`, `--until` e
  `--no-stream`.
- **O agente filtrou a saída?** O `docker inspect` completo é um JSON longo; o que importa é o
  `State`.

## 3 · A conferência pelas fontes

Confira o que o agente afirmou, fonte por fonte:

```bash
docker compose ps
# só o app aparece: o ps mostra o que está rodando

docker compose ps -a
# o postgres em Exited (1)

docker compose logs postgres
# o motivo: o banco não foi inicializado e a senha do superusuário não foi definida

docker compose logs app
# o erro que a página mostrou: failed to resolve host 'postgres'

docker inspect 11-diagnostico-postgres-1 --format '{{json .State}}'
# Status exited, ExitCode 1, OOMKilled false, e a hora em que terminou

docker compose stats --no-stream
# o consumo do app; o postgres não aparece, porque não está rodando

docker compose stats --no-stream -a
# com -a, o postgres aparece com 0B / 0B

docker compose exec app env
# o DATABASE_URL que o agente recebeu: o endereço está certo

docker compose exec app getent hosts postgres
# não resolve: container parado sai do DNS da rede
```

O `events` mostra o que acontece a partir de agora. Deixe-o num segundo terminal e suba o
banco de novo:

```bash
# terminal 2
docker compose events

# terminal 1
docker compose up -d postgres
# no terminal 2: start e, logo depois, die do postgres com exitCode=1
```

`logs -f`, `events` (sem `--until`) e `stats` (sem `--no-stream`) não terminam sozinhos:
acompanham a stack até o `Ctrl+C`.

## 4 · A correção

Descomente a linha `POSTGRES_PASSWORD` do serviço `postgres` no `compose.yaml`:

```bash
docker compose up -d
docker compose ps
# os dois serviços rodando; recarregue a página
docker compose down
```
