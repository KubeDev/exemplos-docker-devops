# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `09`, demo da aula **Drivers de Rede: bridge e host, localhost e Nome de Serviço**. O
agente grava a conversa num Postgres, e a demo sobe os dois containers primeiro numa rede bridge
declarada e depois com `network_mode: host`, trocando entre `postgres` e `localhost` no endereço
do banco.

- O código é o da `08` sem o volume. O `src/agente.py` só troca o `SqliteSaver` pelo
  `PostgresSaver`, com a conexão vinda do `DATABASE_URL`; o resto do agente não muda.
- O `src/web.py` é encanamento: lista as sessões direto da tabela `checkpoints` do Postgres e
  remonta a conversa a partir do estado gravado.
- A conexão com o banco acontece quando a página é aberta (o Streamlit importa o `agente.py` na
  primeira execução da página), não no boot do container. É isso que deixa o `depends_on`
  simples suficiente, e é por isso que a falha do `DB_HOST` trocado aparece na página. Não mova a
  conexão para o início do processo.
- Dois arquivos, executados um por vez, os dois na 8501: `compose.bridge.yaml` e
  `compose.host.yaml`. O `build: .` está nos dois para cada arquivo ser autocontido.
- O Postgres não publica porta no bridge: só o agente precisa alcançá-lo.
- Sem volume no Postgres: a conversa some no `down`. Persistência é a pasta `08`.
- `depends_on` simples, sem healthcheck nem `condition`: a aula só menciona que ele espera o
  container iniciar, não o serviço ficar pronto. Condições e healthcheck do Compose estão fora do
  módulo.
- Fora da pasta: o driver none, a rede `bridge` padrão do Docker, overlay, macvlan e ipvlan.
