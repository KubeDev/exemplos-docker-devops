# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `13`, demo da aula **Agente LangChain com MCP do Docker: acesso ao Engine**. O assunto é o
`agente.py`; o resto é a stack que ele investiga, copiada da `11`.

- **O defeito é o estado de partida.** A linha `# POSTGRES_PASSWORD: agente` fica comentada.
- **O agente roda no host.** Dentro de um container ele precisaria do `docker.sock` montado, que é
  assunto da `19`.
- Só `list_containers` e `fetch_container_logs` são entregues. Não acrescente tool de escrita nem
  aprovação humana.
- O MCP server é fixado em `0.3.0`, a versão testada. Não há tool de `inspect`.
- `langchain.mcp` está em beta: o aviso é silenciado para não poluir o terminal. Ao atualizar o
  LangChain, confira se a API mudou.
- O `src/` é igual ao da `11`: alterou lá, altere aqui.
- Fora da pasta: construir MCP server, catálogo e gateway de MCP, daemon remoto.
