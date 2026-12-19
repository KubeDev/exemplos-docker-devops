# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `11`, demo da aula **Diagnóstico com logs, inspect, events, stats e exec**. A stack é o
agente com o Postgres, e o Postgres sai com código 1 porque falta o `POSTGRES_PASSWORD`. A demo
percorre as fontes do Compose e o `docker inspect`: primeiro o agente de codificação investiga,
depois a conferência é feita na mão.

- **O defeito é o estado de partida.** A linha `# POSTGRES_PASSWORD: agente` fica comentada no
  `compose.yaml`. Descomentar é o passo de correção da demo; deixe-a comentada no repositório.
- O código é o da `09`, sem o `DB_HOST` e sem rede declarada: a rede `default` do Compose basta.
  Do `src/`, só o comentário da conexão no `agente.py` muda.
- A conexão com o banco acontece quando a página abre. Por isso o agente fica de pé com o banco
  morto e o erro aparece na página. Não mova a conexão para o início do processo: o agente
  passaria a sair com erro também, e a demo ganharia um segundo sintoma.
- O sintoma é `failed to resolve host 'postgres'`: container parado sai do DNS da rede. A pista
  aponta para a rede de propósito; a causa está no log do `postgres`.
- Sem `restart` no `postgres`: restart policy é a pasta `12`.
- Fora da pasta: erro de build, healthcheck, limites de recurso.
