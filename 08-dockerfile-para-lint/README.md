# 08 · Agente com um Dockerfile para revisar

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit, na porta 8501.

O `Dockerfile` constrói a imagem, mas não segue as boas práticas que o capítulo apresentou. A
pasta é o ponto de partida para rodar o Hadolint e corrigir os apontamentos.

## Executar

```bash
hadolint Dockerfile
docker compose up --build
```

A `ANTHROPIC_API_KEY` no `compose.yaml` é fictícia: a interface sobe, mas o agente só
responde com uma chave real. Troque o valor só na sua cópia local e nunca faça commit dela.
