"""Mostra onde o processo está rodando: no host ou dentro do Dev Container."""

import getpass
import os
import platform

print(f"sistema:  {platform.system()} {platform.machine()}")
print(f"python:   {platform.python_version()}")
print(f"usuário:  {getpass.getuser()}")
print(f"pasta:    {os.getcwd()}")
