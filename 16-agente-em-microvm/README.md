# 16 · Agente autônomo numa microVM

A todolist das pastas `14` e `15`, agora com o agente de codificação numa microVM, com kernel e
Docker próprios. O agente sobe os containers do projeto sem usar o Docker da sua máquina.

| Peça | Papel |
|---|---|
| `compose.yaml` | a aplicação e o Postgres |
| `scripts/` | o modo de operar: `test` e `up` |
| `CLAUDE.md` | a regra que o agente lê |

O ambiente é o [Docker Sandboxes](https://docs.docker.com/ai/sandboxes/) (`sbx`). A aplicação não
usa chave de API.

## 0 · Preparação

```bash
sbx login
sbx policy init balanced         # nega por padrão e libera destinos comuns de desenvolvimento
sbx secret set anthropic         # pede a chave; ela fica na sua máquina
```

Derrube os exemplos `14` e `15`: a demo usa a porta `8000`.

## 1 · O ambiente

```bash
sbx create --name todolist claude .

uname -a                          # o kernel da sua máquina
sbx exec todolist uname -a        # o kernel da microVM
docker ps                         # os containers da sua máquina
sbx exec todolist docker ps       # nenhum deles aparece
```

## 2 · A tarefa

```bash
sbx run --name todolist
```

O agente abre em modo autônomo. Peça uma alteração no código, por exemplo:

> Adicione à todolist a opção de excluir uma tarefa, com testes, e rode a suíte completa.

E depois:

> suba a aplicação

## 3 · O Docker é dele

Em outro terminal:

```bash
sbx exec todolist docker ps       # a aplicação e o Postgres
docker ps                         # nada disso na sua máquina
```

## 4 · O resultado

```bash
sbx port publish todolist 8000:8000
# abra http://localhost:8000
git diff                          # o projeto está montado: a alteração já está aqui
```

## 5 · A rede

```bash
sbx exec todolist curl -sI https://example.com
sbx policy log todolist           # example.com bloqueado

sbx policy allow network --sandbox todolist example.com
sbx exec todolist curl -sI https://example.com
```

## 6 · A credencial

```bash
sbx exec todolist env
# a chave da Anthropic não está ali, e o agente funcionou
```

Quem coloca a chave na requisição é um proxy, fora da microVM.

## 7 · O descarte

```bash
sbx stop todolist
sbx rm todolist
```

A microVM some com os containers, as imagens e o banco. O código alterado fica na pasta.

## O limite

A pasta do projeto está montada: o que o agente alterar ou apagar nela chega à sua máquina. Para um
repositório em que você não confia, o `sbx create --clone` trabalha numa cópia.
