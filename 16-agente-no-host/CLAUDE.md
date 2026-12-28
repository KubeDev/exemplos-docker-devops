# Todolist

Aplicação Flask (`src/app.py`) com Postgres. O ambiente de trabalho é o Dev Container.

## Operação

Nada deste projeto roda direto na máquina: nem Python, nem `uv`, nem `pytest`. Use só `scripts/`:

- `scripts/up`: sobe o ambiente. Rode antes de qualquer outro.
- `scripts/test`: roda os testes. Rode antes de entregar uma alteração.
- `scripts/exec <comando>`: executa qualquer outro comando dentro do Dev Container.
- `scripts/down`: derruba o ambiente e apaga as tarefas gravadas. Só quando o usuário pedir.
