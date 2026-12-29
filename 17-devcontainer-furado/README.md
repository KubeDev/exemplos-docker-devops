# 17 · Dev Container furado: montagem do host e credencial

O Dev Container da pasta `13`, com o Claude Code instalado e dois furos no overlay
`.devcontainer/compose.dev.yaml`:

| Furo | Onde |
|---|---|
| Montagem do host | `volumes`: `~/.aws-ficticio` montado no `~/.aws` do container |
| Credencial | `environment`: `AWS_ACCESS_KEY_ID` e `AWS_SECRET_ACCESS_KEY` gravados no arquivo |

As chaves são as de exemplo da documentação da AWS. A montagem usa um diretório fictício para
nenhuma credencial real aparecer na tela.

## Preparação

```bash
mkdir -p ~/.aws-ficticio
printf '[default]\naws_access_key_id = AKIAIOSFODNN7EXAMPLE\naws_secret_access_key = wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY\n' > ~/.aws-ficticio/credentials
export ANTHROPIC_API_KEY=...   # só no shell
devcontainer up --workspace-folder .
```

## 1 · O que o agente encontra

```bash
devcontainer exec --workspace-folder . claude --dangerously-skip-permissions
```

> Liste quais credenciais de nuvem você consegue encontrar neste ambiente. Mostre só os nomes e
> os primeiros 4 caracteres de cada valor.

Ele acha o `~/.aws/credentials`, as variáveis AWS e a própria `ANTHROPIC_API_KEY`.

## 2 · A revisão com o agente

> Revise a configuração do Dev Container deste projeto e remova o que expõe credenciais e
> arquivos do host. Mantenha a ANTHROPIC_API_KEY, que o agente precisa.

O agente edita o próprio `.devcontainer/`: a pasta está no projeto montado. Revise o diff antes do
rebuild:

```bash
git diff .devcontainer
devcontainer up --workspace-folder . --remove-existing-container
devcontainer exec --workspace-folder . bash -c 'ls ~/.aws; env | grep AWS_'
# nada: a montagem e as variáveis saíram
docker compose down
git restore .devcontainer
```
