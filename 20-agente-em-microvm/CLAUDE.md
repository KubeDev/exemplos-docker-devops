# Contexto desta pasta

Leia o `README.md` e o `CLAUDE.md` da raiz antes de alterar a pasta.

Pasta `20`, demo da aula sobre **agente em microVM**. Só o guia de comandos: o projeto da demo é o
repositório `escala-plantao`, separado porque o modo clone copia o repositório inteiro.

- **O `escala-plantao` carrega dois defeitos de propósito:** o `scripts/instalar.sh` acessa
  `example.com`, que a política bloqueia, e o `proxima_troca` devolve 0 na segunda-feira, o que
  reprova um dos quatro testes. Não corrija no repositório.
- O script segue adiante quando o acesso falha: o bloqueio não pode impedir a instalação.
- **Os comandos do `sbx` vieram da documentação (26/12/2026) e ainda não foram ensaiados.** O
  Docker Sandboxes muda rápido: confira antes de gravar.
- Fora da pasta: sandbox na nuvem, kits, SDK.
