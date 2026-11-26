# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `06`, demo da aula **Multi-stage Build e Imagem Distroless**. Os dois Dockerfiles ficam
prontos e são navegados em aula, sem nada digitado.

- O `main.go` é o menor serviço HTTP possível, só com a biblioteca padrão. Sem dependências no `go.mod`.
- O build gera binário estático (`CGO_ENABLED=0`), o que permite a base `distroless/static`.
- Os dois serviços do `compose.yaml` são independentes; não se comunicam.
