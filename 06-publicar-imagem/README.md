# 06 · Agente pronto para publicar no Docker Hub

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit, na porta 8501.

O `Dockerfile` é o mesmo que passou limpo no lint da pasta `05`. Falta dar à imagem um nome
completo de registry e publicá-la no Docker Hub, primeiro pela CLI e depois pelo Compose.

Os comandos usam o namespace `fabricioveronez`. Para publicar na sua conta, troque pelo seu
usuário do Docker Hub nos comandos e no `compose.yaml`.

## Antes de publicar

```bash
docker login
```

Use um token de acesso pessoal no lugar da senha.

## Fluxo 1 · CLI

```bash
# 1. Build com nome curto: vale só na sua máquina
docker build -t central-plataforma .

# 2. Nome completo: registry, namespace, repositório e tag
docker tag central-plataforma docker.io/fabricioveronez/central-plataforma:1.0.0
docker image ls

# 3. Envio: o primeiro push cria o repositório no Docker Hub
docker push docker.io/fabricioveronez/central-plataforma:1.0.0

# 4. Outra tag para a mesma imagem: nenhuma camada sobe de novo
docker tag docker.io/fabricioveronez/central-plataforma:1.0.0 docker.io/fabricioveronez/central-plataforma:1.0
docker push docker.io/fabricioveronez/central-plataforma:1.0
```

## Fluxo 2 · Compose

```bash
# 1. Sem `image`, o serviço tem só um nome local e fica fora do push
docker compose build
docker compose push
```

No `compose.yaml`, descomente a linha `image:` e rode:

```bash
# 2. Com `image`, o build já sai com o nome completo
docker compose build
docker image ls
docker compose push
```

O Compose grava labels próprios na imagem (`com.docker.compose.*`): a imagem que ele constrói
não é a mesma do `docker build`, mesmo com o mesmo `Dockerfile`. O push dela na `1.0.0` move a
tag para a imagem nova; a `1.0` continua na imagem do fluxo 1. As camadas já estão no
Docker Hub e não sobem de novo.

## Executar

```bash
docker compose up --build
```

A `ANTHROPIC_API_KEY` no `compose.yaml` é fictícia: a interface sobe, mas o agente só
responde com uma chave real. Troque o valor só na sua cópia local e nunca faça commit dela.
