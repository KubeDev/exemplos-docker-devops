# 07 · Agente com um Dockerfile para revisar

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit, na porta 8501.

A pasta traz os dois lados da revisão:

| Arquivo | Papel |
|---|---|
| `Dockerfile` | Constrói a imagem, mas não segue as boas práticas do capítulo |
| `Dockerfile.corrigido` | A mesma imagem revisada: lint limpo e usuário não-root |
| `compose.yaml` | Aponta para o `Dockerfile` com problemas, com o corrigido comentado e a porta errada de propósito |

## Demo

```bash
hadolint Dockerfile                    # os apontamentos do Dockerfile original
docker compose build --check           # build checks do BuildKit, sem construir
hadolint Dockerfile.corrigido          # limpo
```

No `compose.yaml`, troque o comentário entre as linhas `dockerfile: Dockerfile` e
`dockerfile: Dockerfile.corrigido`:

```bash
docker compose build --check           # nenhum aviso
docker compose up --build              # sobe, mas a página não abre na 8000
```

Troque o comentário entre as linhas `8000:8000` e `8501:8501` e rode `docker compose up` de
novo: a aplicação abre em http://localhost:8501.

A `ANTHROPIC_API_KEY` no `compose.yaml` é fictícia: a interface sobe, mas o agente só
responde com uma chave real. Troque o valor só na sua cópia local e nunca faça commit dela.
