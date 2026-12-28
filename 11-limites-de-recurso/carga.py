"""Gerador de carga do teste de estresse.

MODO=cpu ocupa a CPU sem parar. MODO=memoria aloca 50 MB por segundo e escreve quanto já alocou.
"""

import os
import time

BLOCO_MB = 50
TETO_MB = 2048  # proteção para rodar sem limite: o script para de alocar aqui

modo = os.environ.get("MODO", "cpu")
print(f"modo: {modo}", flush=True)

if modo == "memoria":
    blocos = []
    while len(blocos) * BLOCO_MB < TETO_MB:
        blocos.append(b"x" * BLOCO_MB * 1024 * 1024)
        print(f"alocado: {len(blocos) * BLOCO_MB} MB", flush=True)
        time.sleep(1)
    print("teto do script atingido", flush=True)
    time.sleep(3600)
else:
    while True:
        pass
