# 14 · Agente no host, Dev Container como ambiente

Uma todolist em Flask com Postgres. O agente de codificação roda na sua máquina e opera o projeto
pelos scripts, que levam cada comando para dentro do Dev Container.

| Peça | Papel |
|---|---|
| `.devcontainer/` | o ambiente onde o projeto roda |
| `scripts/` | o modo de operar: `up`, `test`, `exec`, `down` |
| `CLAUDE.md` | manda o agente operar só pelos scripts |

A aplicação não usa chave de API.

## 1 · O agente opera o projeto

Com o ambiente derrubado, abra o agente de codificação nesta pasta e peça:

> rode os testes do projeto

O pedido não cita o Dev Container: a regra e os scripts mostram o caminho. Os testes gravam e leem
no Postgres, então só passam depois do `scripts/up`. Confira que a pasta não ganhou `.venv`.

## 2 · Os scripts na mão

```bash
scripts/up      # pode rodar de novo com o ambiente já de pé
scripts/test
scripts/exec uv run python src/app.py
# abra http://localhost:8000
scripts/down
```

## O limite

O script orienta o agente, mas não o isola: o shell dele continua na sua máquina, e um comando fora
dos scripts roda nela.
