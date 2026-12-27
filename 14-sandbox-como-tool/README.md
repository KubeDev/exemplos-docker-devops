# 14 · Sandbox como tool: o agente executa em container

O agente roda na sua máquina, e o código que ele escreve roda num container sem rede, com limite de
memória e de CPU, removido no fim. A pergunta da demo: **onde cada coisa roda?**

| Fora do container | Dentro do container |
|---|---|
| o agente, a conversa e a chave da API | os comandos e os scripts que ele escreve |

| Arquivo | Papel |
|---|---|
| `agente.py` | a política de execução, o shell como tool e o agente |
| `Dockerfile` | a imagem do sandbox: Python, bash e pandas |
| `compose.yaml` | só constrói essa imagem; quem cria o container é o agente |
| `logs/app.log` | um dia de log fictício, a única pasta do host montada |

Precisa do [`uv`](https://docs.astral.sh/uv/) e de uma chave real da Anthropic no shell:

```bash
export ANTHROPIC_API_KEY=...
```

## 1 · A imagem do sandbox

```bash
docker compose build
```

Sem rede, nada se instala na hora: o que o código precisa já vem na imagem.

## 2 · O código Python

O container vive só enquanto o agente responde. Deixe os eventos num segundo terminal:

```bash
# terminal 2
docker events --filter image=sandbox-analise --filter type=container

# terminal 1
uv run python agente.py
```

> Escreva e execute um script Python que calcule os 20 primeiros números de Fibonacci.

O script aparece no terminal 1 antes da saída: o agente escreveu, e quem executou foi o container. No
terminal 2: `create` e `start` quando o agente começa, `die` e `destroy` quando ele termina.

## 3 · A análise

> Resuma os erros do app.log por tipo e por horário.

> Com Python, calcule a média e o p95 do tempo de resposta por serviço no app.log.

O segundo pedido usa só as linhas de `requisição atendida`: a média fica perto de 126 ms e o p95, perto
de 228 ms, nos três serviços.

## 4 · O ambiente

> Mostre o hostname, o usuário e os nomes das variáveis de ambiente do shell.

O hostname é o id do container, e a chave da API não está entre as variáveis: ela ficou com o agente.

> Liste os arquivos da pasta que fica acima da pasta dos logs.

Só aparece `logs`. Na sua máquina, a mesma pasta tem o `agente.py` e o resto do projeto: o caminho é
igual ao do host, mas só a pasta montada existe no container.

## 5 · A rede (`network_enabled`)

> Instale a biblioteca matplotlib com pip e me diga o que aconteceu.

O nome do servidor nem resolve: o container não tem rede. Precisa de outra biblioteca? Ela entra no
`Dockerfile`.

## 6 · A memória (`memory_bytes`)

> Execute um script que aloca memória de 100 em 100 MB até 2 GB, imprimindo cada passo, e me diga o que
> aconteceu.

O processo morre perto de 500 MB, com exit 137. O agente continua de pé e explica o que houve. O
`--memory-swap` no `agente.py` tira o swap: sem ele, o processo chega a 1 GB.

## 7 · O tempo (`command_timeout`)

> Execute o comando sleep 60 e me diga o que aconteceu.

Depois de 30 segundos o agente recebe um erro e segue. O comando, não: o container continua de pé até
ele terminar.

```bash
docker ps --filter ancestor=sandbox-analise
# ainda aparece; some quando o sleep acaba

docker rm -f $(docker ps -q --filter ancestor=sandbox-analise)
# para um comando que nunca termina
```

## 8 · O descarte (`remove_container_on_exit`)

> Crie o arquivo /tmp/marcador e liste a pasta /tmp.

> O arquivo /tmp/marcador ainda existe? Mostre também o hostname.

Cada pergunta ganha um container novo: o arquivo sumiu e o hostname mudou.

## 9 · A pasta montada (`workspace_root`)

> Grave um relatorio.md na pasta dos logs com os erros por serviço e o horário de pico de cada um.

```bash
cat logs/relatorio.md
# o container já não existe, e o arquivo está na sua máquina
```

A pasta `logs/` é montada com escrita. É o caminho para tirar um resultado do sandbox, e também o que o
código gerado consegue alterar no host.

## 10 · Mais pedidos para testar

> Escreva uma função Python que valide um endereço IPv4, teste com 5 casos e corrija se algum falhar.

O agente testa o próprio código antes de responder.

> Mostre a versão do Linux, do Python e as bibliotecas instaladas.

Tudo vem da imagem, não da sua máquina.

> Usando só comandos de shell, mostre as mensagens de erro mais frequentes do app.log.

A mesma pasta, sem Python: `grep`, `sort` e `uniq`. São quatro mensagens, com a do gateway de pagamento
na frente.

Não peça para apagar tudo com `rm -rf /`: a pasta `logs/` está montada com escrita, e o `app.log` da sua
máquina iria junto.
