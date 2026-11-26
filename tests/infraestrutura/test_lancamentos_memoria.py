
from datetime import datetime, timedelta

import pytest

from ecommerce.categoria import Categoria
from ecommerce.conta import Conta
from ecommerce.receita import Receita
from ecommerce.infraestrutura.repositorios.lancamentos_memoria import (
    RepositorioLancamentosMemoria
)


@pytest.fixture
def repositorio():
    return RepositorioLancamentosMemoria()


@pytest.fixture
def categoria():
    return Categoria("Salário")


@pytest.fixture
def receita(categoria):
    return Receita("Salário mensal", 3000, categoria)


def test_adicionar_e_obter_lancamento(repositorio, receita):
    repositorio.adicionar(receita)

    resultado = repositorio.obter(receita.id)

    assert resultado is receita


def test_listar_lancamentos(repositorio, receita):
    repositorio.adicionar(receita)

    assert repositorio.listar() == [receita]


def test_nao_adicionar_id_duplicado(repositorio, receita):
    repositorio.adicionar(receita)

    with pytest.raises(ValueError):
        repositorio.adicionar(receita)


def test_obter_lancamento_inexistente(repositorio):
    with pytest.raises(ValueError):
        repositorio.obter("id-inexistente")


def test_atualizar_lancamento(repositorio, categoria, receita):
    repositorio.adicionar(receita)

    atualizado = Receita(
        "Salário atualizado",
        3500,
        categoria,
        id=receita.id
    )

    repositorio.atualizar(atualizado)

    assert repositorio.obter(receita.id).descricao == "Salário atualizado"
    assert repositorio.obter(receita.id).valor == 3500


def test_atualizar_lancamento_inexistente(repositorio, receita):
    with pytest.raises(ValueError):
        repositorio.atualizar(receita)


def test_remover_lancamento(repositorio, receita):
    repositorio.adicionar(receita)

    repositorio.remover(receita.id)

    assert repositorio.listar() == []


def test_remover_lancamento_inexistente(repositorio):
    with pytest.raises(ValueError):
        repositorio.remover("id-inexistente")


def test_listar_por_conta(repositorio, receita):
    conta = Conta("Conta principal", 0)
    conta.adicionar_lancamento(receita)

    repositorio.adicionar(receita)

    resultado = repositorio.listar_por_conta(conta.id)

    assert resultado == [receita]


def test_listar_por_periodo(repositorio, categoria):
    agora = datetime.now()

    receita = Receita(
        "Salário",
        3000,
        categoria,
        data=agora
    )

    repositorio.adicionar(receita)

    inicio = agora - timedelta(days=1)
    fim = agora + timedelta(days=1)

    resultado = repositorio.listar_por_periodo(inicio, fim)

    assert resultado == [receita]
