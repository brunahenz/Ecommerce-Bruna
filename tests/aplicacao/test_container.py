import pytest

from ecommerce.composicao.container import Container
from ecommerce.infraestrutura.repositorios.lancamentos_memoria import (
    RepositorioLancamentosMemoria,
)
from ecommerce.infraestrutura.repositorios.lancamentos_sqlite import (
    RepositorioLancamentosSQLite,
)


def test_container_com_repositorio_em_memoria():
    container = Container("memoria")

    assert isinstance(
        container.repositorio,
        RepositorioLancamentosMemoria
    )


def test_container_com_repositorio_sqlite():
    container = Container("sqlite", ":memory:")

    assert isinstance(
        container.repositorio,
        RepositorioLancamentosSQLite
    )
    container.conexao.close()


def test_container_rejeita_tipo_invalido():
    with pytest.raises(ValueError):
        Container("invalido")


def test_casos_de_uso_compartilham_o_mesmo_repositorio():
    container = Container("memoria")

    assert container.cadastrar_lancamento.repositorio is container.repositorio
    assert container.consultar_lancamento.repositorio is container.repositorio
    assert container.listar_lancamentos.repositorio is container.repositorio
    assert container.atualizar_lancamento.repositorio is container.repositorio
    assert container.remover_lancamento.repositorio is container.repositorio
    