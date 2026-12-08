# 08 · A conversa do agente na camada de escrita, num volume e num bind mount

O agente é a central da plataforma cloud das pastas anteriores: a triagem transfere a conversa
para os especialistas de FinOps e Capacidade. A diferença é que a conversa agora fica gravada
num arquivo SQLite, `/app/dados/conversas.db`. A barra lateral lista as sessões gravadas.

Toda sessão é gravada no banco assim que nasce: ao abrir a página (se o banco estiver vazio) e
a cada clique em **Nova conversa**. A demo não precisa conversar com o modelo; a pergunta é só
esta: depois de cada comando, as sessões continuam no combo?

| Passo | Onde fica `/app/dados` | `stop`/`start` | `down`/`up` | `down -v` |
|---|---|---|---|---|
| 1 | Camada de escrita do container | continua | some | some |
| 2 | Volume gerenciado `conversas` | continua | continua | some |
| 3 | Bind mount de `./dados` | continua | continua | continua |

"Some" aparece no combo como uma única sessão nova: a página abriu com o banco vazio e criou
outra.

O `compose.yaml` traz uma chave fictícia como padrão: a interface sobe e as sessões são
gravadas sem chave real. Para conversar com o agente, passe a sua pelo shell:

```bash
export ANTHROPIC_API_KEY=sua-chave
```

## 1 · Sem montagem: a camada de escrita

O `compose.yaml` começa sem `volumes`.

```bash
docker compose up -d --build
# abra http://localhost:8501 e clique em "Nova conversa": duas sessões no combo

docker compose stop
docker compose start
# as duas sessões continuam no combo

docker compose down
docker compose up -d
# só uma sessão nova: a camada de escrita foi apagada com o container
docker compose down
```

## 2 · Volume gerenciado

Descomente o bloco do passo 2 no serviço e o `volumes:` do projeto, no fim do arquivo.

```bash
docker compose up -d
# abra a página e clique em "Nova conversa": duas sessões

docker compose down
docker compose up -d
# as sessões voltam: o volume não é do container

docker volume ls
docker volume inspect 08-volume-e-bind-mount_conversas
# o Docker escolhe onde guardar (Mountpoint)

docker compose down -v
docker compose up -d
# só uma sessão nova: o -v apaga o volume do projeto
docker compose down
```

Comente de novo os dois blocos do passo 2.

## 3 · Bind mount de `./dados`

Descomente o bloco do passo 3.

```bash
docker compose up -d
# abra a página e clique em "Nova conversa": duas sessões

ls -la dados/
# conversas.db aparece na sua máquina

docker compose down -v
docker compose up -d
# as sessões continuam: o -v não apaga o que é do host

docker compose down
rm dados/conversas.db
docker compose up -d
# só uma sessão nova: só apagando o arquivo
docker compose down
```
