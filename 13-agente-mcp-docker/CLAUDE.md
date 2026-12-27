# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `13`, demo da aula **Agente LangChain com MCP do Docker: acesso ao Engine**. O assunto é o
`agente.py`; o resto é a stack que ele investiga, copiada da `11`.

- **O defeito é o estado de partida.** A linha `# POSTGRES_PASSWORD: agente` fica comentada.
- **Tudo no Compose, por HTTP.** O agente é uma página Streamlit na `8502` e fala com o `mcp-docker`
  pela rede do Compose. Só o `mcp-docker` monta o `docker.sock`: não monte no `agente`.
- **Não publique a porta do `mcp-docker`.** Ele não tem autenticação e controla o daemon.
- Pela linha de comando o `mcp-server-docker` só atende por stdio. O `mcp-docker/Dockerfile` sobe o
  mesmo `app` por HTTP com `app.run('streamable-http')`.
- O `app` e o `agente` usam o mesmo `Dockerfile`; o `command` do Compose troca a página.
- Só `list_containers` e `fetch_container_logs` são entregues. Não acrescente tool de escrita nem
  aprovação humana.
- O MCP server é fixado em `0.3.0`, a versão testada. Não há tool de `inspect`.
- `langchain.mcp` está em beta: o aviso é silenciado para não poluir o log. Ao atualizar o
  LangChain, confira se a API mudou.
- O `src/` é igual ao da `11`: alterou lá, altere aqui.
- Fora da pasta: construir MCP server, catálogo e gateway de MCP, daemon remoto.
