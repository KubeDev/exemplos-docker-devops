# 12 · Dev Container mínimo, pela CLI e pelo VS Code

O menor Dev Container que funciona: um `devcontainer.json` com uma imagem. A pergunta da demo:
**o mesmo arquivo serve a clientes diferentes?** Aqui, a Dev Containers CLI e o VS Code.

| Chave | O que faz |
|---|---|
| `image` | a imagem de onde o ambiente nasce |
| `remoteUser` | o usuário com que os comandos rodam lá dentro |
| `customizations` | o que é de uma ferramenta só (aqui, as extensões Python e Docker do VS Code) |

O `onde_estou.py` mostra onde o processo roda: sistema, versão do Python, usuário e pasta.

## Pré-requisito

A Dev Containers CLI (`npm install -g @devcontainers/cli`).

## 1 · No host

```bash
python3 onde_estou.py
# o sistema, o Python, o usuário e a pasta da sua máquina
```

## 2 · Pela Dev Containers CLI

```bash
devcontainer up --workspace-folder .
devcontainer exec --workspace-folder . python onde_estou.py
# sistema Linux, Python 3.12, usuário vscode, pasta em /workspaces
```

A CLI monta a raiz do repositório git, não só esta pasta: por isso a pasta aparece como
`/workspaces/exemplos-docker-devops/12-devcontainer-minimo`.

A CLI não tem `down`. Para encerrar, remova o container pelo label que ela grava:

```bash
docker rm -f $(docker ps -aq --filter "label=devcontainer.local_folder=$PWD")
```

## 3 · Pelo VS Code

Com a extensão Dev Containers instalada, abra esta pasta e use **Reopen in Container**. No
terminal do VS Code:

```bash
python onde_estou.py
# o mesmo resultado do passo 2: o arquivo é o mesmo
```
