# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `13`, demo da aula **Sandbox como tool: agente LangChain executando em container**.

- **Um arquivo Python só.** A política, o middleware e o agente ficam no `agente.py`.
- O `compose.yaml` existe só para o `docker compose build`. Não rode `up`: o container termina na
  hora. Quem cria o container do sandbox é o `DockerExecutionPolicy`, com `docker run`.
- Imagem própria porque o middleware abre `/bin/bash`, que a imagem padrão dele (Alpine) não traz, e
  porque sem rede o pandas não se instala na hora.
- Sem `env` no `ShellToolMiddleware`, nenhuma variável do host vai para o container. Não passe `env`.
- O container dura um turno do agente: cada pergunta cria outro, e o `/tmp` não sobrevive.
- O `logs/app.log` é fictício e tem dois picos: 10h (redis, no catalogo) e 14h (gateway de pagamento,
  no checkout). São 216 linhas de `ERROR`.
- **O `--memory-swap` é necessário.** O `DockerExecutionPolicy` só passa `--memory`, e o Docker libera
  swap do mesmo tamanho: sem ele, o processo chegou a 1 GB no teste.
- **O timeout não remove o container.** O middleware encerra a sessão, mas o container vive até o
  comando terminar. É um ponto da demo, não um defeito a corrigir aqui.
- Os pedidos do `README.md` foram ensaiados: não reescreva sem testar de novo. Faltam ensaiar com o
  modelo os de 27/12/2026: Fibonacci, média e p95, pasta acima dos logs e a seção 10. Nesse dia o
  prompt de sistema também mudou, então vale repassar os antigos.
- A pasta montada tem no container o mesmo caminho do host: `/Users/...` existe lá dentro, só com
  `logs/`. Por isso o pedido lista a pasta acima, e não `/Users`.
- O `logs/relatorio.md` é gerado na demo e ignorado pelo git.
- Fora da pasta: SDK do Docker, Deep Agents, sandbox na nuvem, allowlist de rede.
