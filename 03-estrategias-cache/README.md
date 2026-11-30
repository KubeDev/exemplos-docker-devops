# 03 · O mesmo agente com e sem cache das dependências

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit.

A mesma aplicação tem dois Dockerfiles, com as mesmas instruções em ordem diferente:

| Arquivo | Ordem | Serviço | Porta |
|---|---|---|---|
| `Dockerfile.sem-cache` | `COPY . .` antes da instalação das dependências | `app-sem-cache` | 8502 |
| `Dockerfile` | `pyproject.toml` e `uv.lock` copiados e instalados antes do código | `app` | 8501 |

As duas imagens têm o mesmo conteúdo. A diferença aparece no segundo build: qualquer alteração
no código faz o `Dockerfile.sem-cache` reinstalar todas as dependências, enquanto o `Dockerfile`
reaproveita a instalação do cache.

## Ver a diferença

Construa as duas imagens uma vez (o primeiro build baixa tudo):

```bash
docker compose build app-sem-cache
docker compose build app
```

Altere uma linha em `src/web.py` e construa de novo, **um serviço por vez** para a saída não se
misturar:

```bash
docker compose build app-sem-cache   # o uv sync roda de novo
docker compose build app             # o uv sync das dependências aparece como CACHED
```

Outras alterações para comparar:

- `touch src/web.py`: tudo `CACHED` nos dois, porque a data de modificação não entra no cache.
- Um comentário no `pyproject.toml`: os dois reinstalam, porque o arquivo de dependências mudou.

## Executar

```bash
docker compose up --build
```

As duas versões ficam em http://localhost:8501 e http://localhost:8502.

A `ANTHROPIC_API_KEY` no `compose.yaml` é fictícia: a interface sobe, mas o agente só
responde com uma chave real. Troque o valor só na sua cópia local e nunca faça commit dela.
