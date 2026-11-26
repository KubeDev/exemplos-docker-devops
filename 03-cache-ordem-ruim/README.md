# 03 · Agente com o build sempre do zero

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit, na porta 8501.

O `Dockerfile` já está pronto e a imagem funciona. O problema aparece na segunda vez: qualquer
alteração no código faz o build reinstalar todas as dependências.

## Executar

```bash
docker compose up --build
```

A interface fica em http://localhost:8501. Para ver o problema, altere uma linha em
`src/web.py` e rode `docker compose build` de novo.

A `ANTHROPIC_API_KEY` no `compose.yaml` é fictícia: a interface sobe, mas o agente só
responde com uma chave real. Troque o valor só na sua cópia local e nunca faça commit dela.
