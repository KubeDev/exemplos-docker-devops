# 01 · Agente sem Dockerfile

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit, na porta 8501.

| Arquivo | Papel |
|---|---|
| `src/` | o agente e a interface |
| `src/Dockerfile` | a imagem do agente |
| `.dockerignore` | o que fica fora do contexto de build |
| `pyproject.toml`, `uv.lock`, `.python-version` | dependências do projeto (Python 3.12, `uv`) |
| `compose.yaml` | o serviço `app`, com build, porta e variáveis |

## Executar

Com Docker Compose:

```bash
docker compose up --build
```

Ou só com o Docker, a partir desta pasta:

```bash
docker build -f src/Dockerfile -t agente-sem-dockerfile .
docker run --rm -p 8501:8501 \
  -e ANTHROPIC_API_KEY=sk-ant-ficticia-nao-e-uma-chave-real \
  -e STREAMLIT_SERVER_HEADLESS=true \
  -e STREAMLIT_BROWSER_GATHER_USAGE_STATS=false \
  agente-sem-dockerfile
```

O `.` no fim do `docker build` é o contexto (esta pasta, onde estão `pyproject.toml` e
`uv.lock`); o `-f` aponta o Dockerfile dentro de `src/`.

A interface fica em http://localhost:8501.

A `ANTHROPIC_API_KEY` é fictícia: a interface sobe, mas o agente só responde com uma chave
real. Troque o valor só na sua cópia local e nunca faça commit dela.
