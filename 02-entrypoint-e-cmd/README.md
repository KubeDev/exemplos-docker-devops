# 02 · Agente com ENTRYPOINT e CMD

O agente é uma central da plataforma cloud: a triagem transfere a conversa para os
especialistas de FinOps e Capacidade, que respondem sobre dados simulados. A interface é
Streamlit, na porta 8501.

O fim do `Dockerfile` tem três blocos, um por passo da demo. Só um fica ativo por vez; os
outros ficam comentados. O repositório guarda o passo 1 ativo.

| Passo | Bloco ativo | Comando final |
|---|---|---|
| 1 | só `CMD` | o CMD inteiro, trocável |
| 2 | só `ENTRYPOINT` | o executável fixo, com os argumentos da execução anexados |
| 3 | `ENTRYPOINT` + `CMD ["--theme.base=light"]` | o executável fixo seguido dos parâmetros padrão do CMD |

## Executar um passo

O `Dockerfile` define o padrão da imagem; o `compose.yaml` sobrescreve na execução. Ative o
bloco do passo no `Dockerfile`, comente os outros e suba reconstruindo. Só a configuração da
imagem muda, então o build vem quase todo do cache.

```bash
docker compose up -d --build
docker compose ps --no-trunc
```

A coluna COMMAND do `docker compose ps` mostra o comando final do container. A interface fica
em http://localhost:8501.

Para passar o parâmetro de inicialização, descomente a linha `command` no `compose.yaml` e suba
de novo. O `command` é o CMD trocado na execução: o `up` recria o container sem reconstruir a
imagem.

```bash
docker compose up -d
docker compose ps -a --no-trunc
```

| Passo | Sem `command` | Com `command: ["--theme.base=dark"]` |
|---|---|---|
| 1 | agente no ar | não sobe: `--theme.base=dark` substituiu o CMD e não é um executável |
| 2 | agente no ar, tema padrão do Streamlit | tema escuro: o argumento foi anexado ao streamlit |
| 3 | tema claro, o parâmetro padrão do CMD | tema escuro: só o CMD foi trocado |

A `ANTHROPIC_API_KEY` no `compose.yaml` é fictícia: a interface sobe, mas o agente só
responde com uma chave real. Troque o valor só na sua cópia local e nunca faça commit dela.
