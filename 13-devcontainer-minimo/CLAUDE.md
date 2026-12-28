# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `13`, demo da aula **Especificação Dev Container: devcontainer.json, CLI e VS Code**. O
mesmo `devcontainer.json` sobe pela Dev Containers CLI e, depois de encerrado, pelo VS Code.

- **Só `image`.** Sem Dockerfile, sem Compose, sem features: o Compose é a pasta `14`.
- O `onde_estou.py` existe para o contraste host × container. Sem dependências: só a biblioteca
  padrão.
- `customizations.vscode` é a única chave de ferramenta. Ela mostra onde fica o que não é
  agnóstico.
- A CLI e o VS Code não compartilham o container na demo: encerra-se o da CLI antes de abrir o
  VS Code.
