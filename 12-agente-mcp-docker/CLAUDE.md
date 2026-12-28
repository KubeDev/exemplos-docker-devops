# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `12`, demo da aula **Agente LangChain com MCP do Docker: acesso ao Engine**. O assunto é o
`agente.py`; o resto é a stack que ele investiga, copiada da `10`.

- **O defeito é o estado de partida.** A linha `# POSTGRES_PASSWORD: agente` fica comentada.
- **Tudo no Compose, por HTTP.** O agente é uma página Streamlit na `8502` e fala com o `mcp-docker`
  pela rede do Compose. Só o `mcp-docker` monta o `docker.sock`: não monte no `agente`.
- **Não publique a porta do `mcp-docker`.** Ele não tem autenticação e controla o daemon.
- Pela linha de comando o `mcp-server-docker` só atende por stdio. O `mcp-docker/server.py` sobe o
  mesmo `app` por HTTP com `app.run('streamable-http')`.
- **O ajuste do `Container.image` no `server.py` é necessário.** Na `0.3.0`, o `list_containers` falha
  inteiro com `ImageNotFound` se um container da máquina aponta para uma imagem que não existe mais. Um
  segundo `up -d --build` já provoca isso: o Compose mantém os containers e troca as imagens.
- O `app` e o `agente` usam o mesmo `Dockerfile`; o `command` do Compose troca a página.
- **O agente recebe tudo:** todas as tools do MCP server e, pela tool `ler_recurso`, os recursos `logs`
  e `stats`. Sem filtro e sem aprovação humana, de propósito.
- O alcance é o Docker da máquina inteira. Ao testar, peça alterações só nos containers desta pasta.
- O MCP server é fixado em `0.3.0`, a versão testada. Não há tool de `inspect`.
- `langchain.mcp` está em beta: o aviso é silenciado para não poluir o log. Ao atualizar o
  LangChain, confira se a API mudou.
- O `src/` é igual ao da `10`: alterou lá, altere aqui.
- Fora da pasta: construir MCP server, catálogo e gateway de MCP, daemon remoto.
