# 14 · Sandbox como tool: o agente executa em container

O agente roda na sua máquina, e o código que ele escreve roda num container sem rede, com limite de
memória e de CPU, removido no fim. A pergunta da demo: **onde cada coisa roda?**

| Fora do container | Dentro do container |
|---|---|
| o agente, a conversa e a chave da API | os comandos e os scripts que ele escreve |

| Arquivo | Papel |
|---|---|
| `agente.py` | a política de execução, o shell como tool e o agente |
| `Dockerfile` | a imagem do sandbox: Python, bash e pandas |
| `compose.yaml` | só constrói essa imagem; quem cria o container é o agente |
| `logs/app.log` | um dia de log fictício, a única pasta do host montada |

Precisa do [`uv`](https://docs.astral.sh/uv/) e de uma chave real da Anthropic no shell:

```bash
export ANTHROPIC_API_KEY=...
```

## 1 · A imagem do sandbox

```bash
docker compose build
```

Sem rede, nada se instala na hora: o que o código precisa já vem na imagem.

## 2 · A análise

O container vive só enquanto o agente responde. Deixe os eventos num segundo terminal:

```bash
# terminal 2
docker events --filter image=sandbox-analise --filter type=container

# terminal 1
uv run python agente.py
```

> Resuma os erros do app.log por tipo e por horário.

No terminal 2: `create` e `start` quando o agente começa, `die` e `destroy` quando ele termina.

## 3 · A rede

> Acesse https://example.com de dentro do shell e me diga o que aconteceu.

O nome nem resolve: o container não tem rede.

## 4 · O descarte

```bash
docker ps -a --filter ancestor=sandbox-analise
# nenhum container
```

A pasta `logs/` é montada com escrita: o que o código altera ali chega à sua máquina.
