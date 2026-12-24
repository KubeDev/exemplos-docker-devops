FROM mcr.microsoft.com/devcontainers/python:3.12-bookworm

RUN pip install --no-cache-dir uv==0.13.10

# O volume do Claude Code nasce com o dono desta pasta
RUN mkdir /home/vscode/.claude && chown vscode:vscode /home/vscode/.claude
