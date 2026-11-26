# 09 · Agente pronto para publicar

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit, na porta 8501.

O `Dockerfile` está pronto, com as práticas do capítulo, e o `compose.yaml` constrói a imagem.
Falta dar à imagem um nome completo de registry e publicá-la.

A versão da imagem fica no label `org.opencontainers.image.version`, recebido pelo argumento de
build `VERSAO` (padrão `1.0.0`).

## Executar

```bash
docker compose up --build
```

## Republicar a mesma tag com outro conteúdo

Depois de publicar a `1.0.0`, este comando gera uma imagem diferente (outro label) com a mesma
tag e publica de novo:

```bash
docker compose build --build-arg VERSAO=1.0.1 && docker compose push
```

A `ANTHROPIC_API_KEY` no `compose.yaml` é fictícia: a interface sobe, mas o agente só
responde com uma chave real. Troque o valor só na sua cópia local e nunca faça commit dela.
