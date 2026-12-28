# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `10`, demo da aula **Limites de CPU e Memória**. Um teste de estresse: o `carga.py`
consome CPU ou memória de forma controlada, e a demo mostra o throttling, o OOM kill e a
restart policy.

- **Não é o agente.** O pico de memória do agente varia e, parado, ele quase não usa CPU: o
  estouro não seria garantido. A carga precisa ser determinística, por isso o `carga.py`.
- O `carga.py` é o processo principal do container. Não troque por um `exec` dentro de outro
  serviço: no OOM o kernel mata o maior processo do cgroup, e o container seguiria de pé, sem
  `OOMKilled` e sem exit 137.
- O `MODO` vem do shell (`${MODO:-cpu}`), como o `DB_HOST` da `09`: nada é editado para trocar
  de modo. O padrão é `cpu`, primeiro passo da demo.
- Sem `memswap_limit`: swap saiu da aula. O Docker libera swap do tamanho do limite, e o kill vem
  perto de 500 MB no Docker Desktop e perto de 256 MB num host sem swap. Não escreva um valor exato
  no `README.md`.
- O `TETO_MB` do `carga.py` é proteção para quem rodar sem limite: o script para de alocar em
  2 GB.
- O `restart: on-failure:3` fica comentado: descomentar é o passo 3 da demo.
- Sem `pyproject.toml`: o `carga.py` só usa a biblioteca padrão.
- Fora da pasta: leitura dos arquivos do cgroup (a aula não desce a esse nível), reservas
  (`reservations`), limite de pids, healthcheck.
