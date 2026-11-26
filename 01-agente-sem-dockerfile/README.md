# 01 · Agente sem Dockerfile

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit, na porta 8501.

A pasta tem o código, o arquivo de dependências e um `compose.yaml` com o serviço `app`, mas
ainda **não tem Dockerfile**: o serviço não tem `build` nem `image`, e o projeto não sobe como
está. Escrever o Dockerfile e ligá-lo ao serviço é a demo.

| Arquivo | Papel |
|---|---|
| `src/` | o agente e a interface |
| `pyproject.toml`, `uv.lock`, `.python-version` | dependências do projeto (Python 3.12, `uv`) |
| `compose.yaml` | o serviço `app`, com porta e variáveis, ainda sem `build` |

## Depois da demo

```bash
docker compose up --build
```

A interface fica em http://localhost:8501.

A `ANTHROPIC_API_KEY` no `compose.yaml` é fictícia: a interface sobe, mas o agente só
responde com uma chave real. Troque o valor só na sua cópia local e nunca faça commit dela.
