"""Sobe o mcp-server-docker por HTTP, em /mcp. Pela linha de comando ele só atende por stdio."""

from docker.errors import ImageNotFound
from docker.models.containers import Container
from mcp_server_docker import app

# A listagem consulta a imagem de cada container. Depois de um rebuild, a imagem de um container
# antigo pode não existir mais, e o erro derrubaria a lista inteira.
imagem_original = Container.image.fget


def imagem_ou_nada(container: Container):
    try:
        return imagem_original(container)
    except ImageNotFound:
        return None


Container.image = property(imagem_ou_nada)

app.run("streamable-http", host="0.0.0.0", port=8000)
