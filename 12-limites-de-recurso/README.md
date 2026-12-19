# 12 · Limites de CPU e memória num teste de estresse

Um teste de estresse provoca o limite de propósito, antes de a produção provocar. Aqui a carga é
o `carga.py`, um gerador com consumo controlado, e o limite está declarado no `compose.yaml`:

| | Limite | O que acontece acima dele | Sinal |
|---|---|---|---|
| CPU | `cpus: "0.5"` | o processo é desacelerado (throttling) | `stats` parado em ~50% |
| Memória | `memory: 256m` | o kernel mata o processo (OOM kill) | exit 137, `OOMKilled: true` |

O `carga.py` tem dois modos, escolhidos pela variável `MODO` (padrão `cpu`):

- `cpu`: um laço sem fim, que pede toda a CPU que houver.
- `memoria`: aloca 50 MB por segundo e escreve `alocado: N MB` no log.

O `memswap_limit` igual ao limite de memória tira o swap do container. Sem ele, o Docker deixa o
container usar swap do mesmo tamanho do limite: o kill vem perto do dobro do valor numa máquina
com swap, e perto do limite numa sem swap.

## 1 · CPU: throttling

```bash
docker compose up -d --build

docker compose stats
# MEM USAGE / LIMIT termina em 256MiB, o limite do compose.yaml
# CPU % perto de 50, com um laço que pediria 100: lento, mas de pé
# Ctrl+C para sair

docker compose down
```

## 2 · Memória: OOM kill

```bash
MODO=memoria docker compose up -d

docker compose logs -f carga
# alocado: 50 MB ... alocado: 250 MB, e o log para: o processo não escreve erro nenhum
# a última linha é do Compose, não do processo: carga-1 exited with code 137

docker compose ps -a
# Exited (137)

docker inspect 12-limites-de-recurso-carga-1 --format '{{json .State}}'
# "OOMKilled":true, "ExitCode":137
```

O processo recebe SIGKILL do kernel e não tem chance de escrever nada. O log não explica o
OOM kill: quem explica é o `inspect`.

## 3 · Restart policy

Descomente o `restart: on-failure:3` no `compose.yaml`:

```bash
# terminal 2
docker compose events

# terminal 1
MODO=memoria docker compose up -d
# espere o terminal 2 mostrar o quarto die (uns 30 segundos)

docker compose ps -a
# Exited (137): o serviço reiniciou, morreu de novo e o Docker desistiu

docker inspect 12-limites-de-recurso-carga-1 --format '{{.RestartCount}}'
# 3: depois da terceira tentativa, o Docker desiste
```

No terminal 2, cada ciclo aparece como `start`, `oom` e `die`. Reiniciar não conserta o
estouro: esconde o problema de quem olha de relance.

```bash
docker compose down
```
