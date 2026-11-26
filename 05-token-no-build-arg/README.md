# 05 · Agente com token no build

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit, na porta 8501.

Uma etapa do build precisa de um token para acessar um índice privado de pacotes. Aqui o acesso é
simulado: o `RUN` só confere que o token chegou. O token é **fictício** e entra pelo
`build.args` do `compose.yaml`.

## Executar

```bash
docker compose build
docker image history --no-trunc 05-token-no-build-arg-app
```

A `ANTHROPIC_API_KEY` no `compose.yaml` é fictícia: a interface sobe, mas o agente só
responde com uma chave real. Troque o valor só na sua cópia local e nunca faça commit dela.
