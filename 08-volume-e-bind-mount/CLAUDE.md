# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `08`, demo da aula **Volume e Bind Mount: Persistindo o Dado Fora do Container**. A
conversa do agente fica num arquivo SQLite (`dados/conversas.db`), e a demo mostra o que
acontece com ele em três lugares: a camada de escrita do container, um volume gerenciado e um
bind mount de `./dados`.

- O código é o da `07` sem o `agente.env` e sem o `ENV MODELO`. O `src/agente.py` só troca o
  `InMemorySaver` pelo `SqliteSaver`; o resto do agente não muda.
- O `src/web.py` é encanamento: lista as sessões direto da tabela `checkpoints` do SQLite, mostra
  "Sessão <uuid>" no combo e remonta a conversa a partir do estado gravado, não da memória do
  Streamlit. É isso que faz a conversa voltar depois do `down`/`up`.
- A sessão é gravada no banco quando nasce (`criar_sessao` no `web.py`: abrir a página com o banco
  vazio ou clicar em "Nova conversa"). A demo roda sem conversar com o modelo; o `compose.yaml`
  tem uma chave fictícia como padrão (`${ANTHROPIC_API_KEY:-...}`) para a interface subir.
- O `Dockerfile` cria `/app/dados` com dono `1000`. Sem isso o volume gerenciado nasce com dono
  root e o agente não grava. Não remova.
- A pasta `dados/` vem no repositório (com `.gitkeep`) para o bind mount não criar a pasta com
  dono root num host Linux. O `.gitignore` ignora `dados/*`, menos o `.gitkeep`; o `.dockerignore` mantém `dados`
  fora da imagem.
- Os passos 2 e 3 vêm comentados no `compose.yaml`. Descomentar um bloco por vez é o caminho da
  demo; nunca os dois `volumes` do serviço ao mesmo tempo.
- Fora da pasta: tmpfs e o `docker.sock` montado (Cap 04 e Cap 05 do módulo).
