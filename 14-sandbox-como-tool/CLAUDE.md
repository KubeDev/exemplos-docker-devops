# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `14`, demo da aula **Sandbox como tool: agente LangChain executando em container**.

- **Um arquivo Python só.** A política, o middleware e o agente ficam no `agente.py`.
- O `compose.yaml` existe só para o `docker compose build`. Não rode `up`: o container termina na
  hora. Quem cria o container do sandbox é o `DockerExecutionPolicy`, com `docker run`.
- Imagem própria porque o middleware abre `/bin/bash`, que a imagem padrão dele (Alpine) não traz, e
  porque sem rede o pandas não se instala na hora.
- Sem `env` no `ShellToolMiddleware`, nenhuma variável do host vai para o container. Não passe `env`.
- O container dura um turno do agente: cada pergunta cria outro, e o `/tmp` não sobrevive.
- O `logs/app.log` é fictício e tem dois picos: 10h (redis, no catalogo) e 14h (gateway de pagamento,
  no checkout). São 216 linhas de `ERROR`.
- Fora da pasta: SDK do Docker, Deep Agents, sandbox na nuvem, allowlist de rede.
