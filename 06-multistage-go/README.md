# 06 · Serviço Go em estágio único e em multi-stage

Um serviço HTTP em Go, sem dependências, que mostra o status da plataforma: o container que
respondeu e a hora em que subiu.

A mesma aplicação tem duas imagens:

| Arquivo | Imagem | Porta |
|---|---|---|
| `Dockerfile.estagio-unico` | estágio único sobre a imagem do Go, com o compilador dentro | 8081 |
| `Dockerfile` | multi-stage: compila no estágio `build` e leva só o binário para o Alpine | 8080 |

## Executar

```bash
docker compose up -d --build
docker compose images
```

As duas versões ficam em http://localhost:8081 e http://localhost:8080.
