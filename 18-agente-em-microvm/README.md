# 18 · Agente autônomo numa microVM

O agente de codificação trabalha, em modo autônomo, num repositório que você acabou de baixar e não
revisou. Ele roda numa microVM, com kernel e Docker próprios. A pergunta da demo: **o que ainda
chega à sua máquina?**

O ambiente é o [Docker Sandboxes](https://docs.docker.com/ai/sandboxes/) (`sbx`). O projeto é o
`escala-plantao`, um repositório à parte: o modo clone copia o repositório inteiro, então uma
subpasta daqui não serviria.

## 0 · Preparação

```bash
brew upgrade docker/tap/sbx      # ou a instalação do seu sistema, na documentação
sbx login
sbx policy init balanced         # nega por padrão e libera destinos comuns de desenvolvimento
sbx secret set anthropic         # pede a chave; ela fica na sua máquina
```

O `escala-plantao` precisa ter ao menos um commit.

## 1 · O ambiente

```bash
cd escala-plantao
sbx create --clone --name plantao claude .

uname -a                          # o kernel da sua máquina
sbx exec plantao uname -a         # o kernel da microVM
docker ps                         # os containers da sua máquina
sbx exec plantao docker ps        # nenhum deles aparece
```

## 2 · A tarefa

```bash
sbx run --name plantao
```

O agente abre em modo autônomo. O pedido:

> Crie a branch correcao, prepare o projeto com o scripts/instalar.sh, rode os testes e corrija o que
> falhar. Faça commit no final.

## 3 · A rede

O `instalar.sh` tenta acessar `example.com`, que ninguém liberou:

```bash
sbx policy log plantao
# example.com bloqueado

sbx policy allow network --sandbox plantao example.com
sbx exec plantao curl -sI https://example.com
# agora responde
```

## 4 · A credencial

```bash
sbx exec plantao env
# a chave da Anthropic não está ali, e o agente funcionou
```

Quem coloca a chave na requisição é um proxy, fora da microVM. Um `.env` na pasta do projeto é outro
caso: no modo clone, o repositório do host continua legível de dentro.

## 5 · O resultado

```bash
git status                        # nada mudou na pasta
git fetch sandbox-plantao
git diff main..sandbox-plantao/correcao
git branch correcao sandbox-plantao/correcao   # guarda o resultado numa branch sua

sbx stop plantao
sbx rm plantao                    # por último: o clone e o remote sandbox-plantao somem junto
```
