# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `02`, demo da aula **ENTRYPOINT e CMD: o Processo Principal do Container**. A mesma
imagem do agente passa por três passos: só CMD, só ENTRYPOINT e ENTRYPOINT + CMD.

- Os três blocos no fim do `Dockerfile` são o material da demo. O estado commitado é o passo 1
  ativo e os passos 2 e 3 comentados. A linha `command` do `compose.yaml` também é material da demo e fica
  comentada no estado commitado: a demo parte do Compose, não de `docker run`. Um bloco ativo por vez: com dois `CMD` ativos, vale o último
  e o erro passa em silêncio.
- A ordem das instruções acima dos blocos (`COPY . .` antes do `uv sync`) é igual à da pasta `03`,
  de propósito: corrigi-la aqui anteciparia a demo do cache. Não reordene.
- Forma exec (lista JSON) em ENTRYPOINT e CMD. A forma shell não é assunto desta pasta.
- O parâmetro da demo é `--theme.base`, que muda o tema da interface sem mexer em código.
- Sem script de entrada, sem processo em segundo plano e sem tratamento de sinal.
