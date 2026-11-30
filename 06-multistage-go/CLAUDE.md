# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `06`, demo da aula **Multi-stage Build**. Os dois Dockerfiles ficam prontos e são
navegados em aula, sem nada digitado.

- O `main.go` é o menor serviço HTTP possível, só com a biblioteca padrão. Sem dependências no `go.mod`.
- O build gera binário estático (`CGO_ENABLED=0`), que roda no Alpine (musl) sem depender da libc.
- O estágio final é `alpine`, com `USER nobody`. Distroless e `scratch` estão fora da aula.
- Os dois serviços do `compose.yaml` são independentes; não se comunicam.
