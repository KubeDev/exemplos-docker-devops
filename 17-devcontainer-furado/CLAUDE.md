# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `17`, demo da aula **Exposição no Dev Container: montagem, credencial e rede de saída**. É
a `13` com a feature do Claude Code e dois furos no overlay.

- **Os furos são o estado de partida.** A montagem de `~/.aws-ficticio` e as variáveis AWS ficam no
  `compose.dev.yaml`; removê-las é o passo da demo, feito pelo agente.
- Só valores fictícios: as chaves de exemplo da documentação da AWS e um diretório que a
  preparação cria. Nunca monte o `~/.aws` real.
- Sem `docker.sock`: o socket é a pasta `16`.
- A rede de saída não tem demo: é apresentada como problema (o agente precisa da API do modelo,
  do registry e do git) e a allowlist é só nomeada.
- A `ANTHROPIC_API_KEY` fica: é a exposição necessária do agente.
