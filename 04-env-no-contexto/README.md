# 04 · Agente com o `.env` no contexto

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit, na porta 8501.

O `Dockerfile` está pronto e copia o projeto com `COPY . .`. Na pasta ficaram um `.env` e um
`app.log` do desenvolvimento local.

O `.env` desta pasta tem uma chave **fictícia** e é versionado de propósito: ele é o material
da demo. É a única pasta do repositório com `.env`.

## Executar

```bash
docker compose up --build
docker compose exec app ls -la /app
```

A interface fica em http://localhost:8501.

A `ANTHROPIC_API_KEY` no `compose.yaml` é fictícia: a interface sobe, mas o agente só
responde com uma chave real. Troque o valor só na sua cópia local e nunca faça commit dela.
