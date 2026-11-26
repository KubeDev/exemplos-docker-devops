# 07 · Agente em estágio único e em multi-stage

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit, na porta 8501.

O mesmo agente tem duas imagens, para comparar com o serviço Go da pasta `06`:

| Arquivo | Imagem | Porta |
|---|---|---|
| `Dockerfile.estagio-unico` | estágio único, com o `uv` na imagem final | 8502 |
| `Dockerfile` | multi-stage: instala as dependências no estágio `build` e leva só o projeto e o `.venv` | 8501 |

As duas usam `python:3.12-slim` como base final: o `.venv` aponta para o Python da imagem,
então o estágio de build e o final precisam da mesma versão.

## Executar

```bash
docker compose up -d --build
docker image ls | grep 07-multistage-agente
```

A `ANTHROPIC_API_KEY` no `compose.yaml` é fictícia: a interface sobe, mas o agente só
responde com uma chave real. Troque o valor só na sua cópia local e nunca faça commit dela.
