# 06 · Serviço Go em estágio único e em multi-stage

Um serviço HTTP em Go, sem dependências, que mostra o status da plataforma: o container que
respondeu e a hora em que subiu.

A mesma aplicação tem duas imagens:

| Arquivo | Imagem | Porta |
|---|---|---|
| `Dockerfile.estagio-unico` | estágio único sobre a imagem do Go | 8081 |
| `Dockerfile` | multi-stage: compila no estágio `build`, roda numa base distroless | 8080 |

## Executar

```bash
docker compose up -d --build
docker image ls | grep 06-multistage-go
```

As duas versões ficam em http://localhost:8081 e http://localhost:8080.

## Depurar um container sem shell

A imagem distroless não tem shell, então `docker compose exec app sh` falha. Um container auxiliar
entra no namespace de PID do alvo:

```bash
docker run --rm -it --pid container:06-multistage-go-app-1 busybox ps
```
