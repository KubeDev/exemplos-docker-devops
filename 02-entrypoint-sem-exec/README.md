# 02 · Painel web com script de entrada

Um painel web em Flask, servido pelo gunicorn na porta 8000. A página mostra o container que
respondeu, o ambiente e a hora em que o serviço subiu.

Antes de iniciar o servidor, o `entrypoint.sh` prepara o serviço: registra o ambiente e grava a
hora de início, que a página mostra.

| Arquivo | Papel |
|---|---|
| `app.py` | a página |
| `entrypoint.sh` | o script de entrada da imagem |
| `requirements.txt` | Flask e gunicorn |
| `Dockerfile` | a imagem, pronta |
| `compose.yaml` | o serviço `app` |

## Executar

```bash
docker compose up -d --build
```

O painel fica em http://localhost:8000. Para parar:

```bash
docker compose stop
```
