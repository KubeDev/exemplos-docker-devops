"""Testes das ferramentas simuladas. Não chamam o modelo nem o banco: rodam sem chave e sem Postgres."""

import json

from src.ferramentas import custos_por_servico, projetar_capacidade, recursos_ociosos


def test_custos_trazem_os_tres_meses():
    custos = json.loads(custos_por_servico.invoke({"projeto": "kube-news"}))
    assert list(custos) == ["2026-08", "2026-09", "2026-10"]


def test_recurso_ocioso_do_kube_news_e_o_node_pool_de_gpu():
    ociosos = json.loads(recursos_ociosos.invoke({"projeto": "kube-news"}))
    assert ociosos[0]["recurso"].startswith("node pool gpu-staging")


def test_trafego_dobrado_estoura_o_banco():
    projecao = json.loads(projetar_capacidade.invoke({"projeto": "kube-news", "multiplicador": 2}))
    assert projecao["replicas_necessarias"] == 5
    assert projecao["gargalos"] == ["banco limitado a 100 conexões, precisa de 140"]
