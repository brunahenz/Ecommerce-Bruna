
import sqlite3
from datetime import datetime, timedelta

import pytest

from ecommerce.categoria import Categoria
from ecommerce.receita import Receita
from ecommerce.despesa import Despesa
from ecommerce.infraestrutura.repositorios.lancamentos_sqlite import (
    RepositorioLancamentosSQLite
)


@pytest.fixture
def conexao():
    conexao = sqlite3.connect(":memory:")
    yield conexao
    conexao.close()


@pytest.fixture
def repositorio(conexao):
    return RepositorioLancamentosSQLite(conexao)


@pytest.fixture
def categoria():
    return Categoria("Salário")


@pytest.fixture
def receita(categoria):
    return Receita("Salário mensal", 3000, categoria)


def test_adicionar_e_obter_lancamento(repositorio, receita):
    repositorio.adicionar(receita)

    resultado = repositorio.obter(receita.id)

    assert resultado.id == receita.id
    assert resultado.descricao == "Salário mensal"
    assert resultado.valor == 3000
    assert resultado.tipo == "receita"


def test_listar_lancamentos(repositorio, receita):
    repositorio.adicionar(receita)

    assert len(repositorio.listar()) == 1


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

    resultado = repositorio.obter(receita.id)

    assert resultado.descricao == "Salário atualizado"
    assert resultado.valor == 3500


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


def test_listar_por_periodo(repositorio, categoria):
    agora = datetime.now()

    receita = Receita(
        "Salário",
        3000,
        categoria,
        data=agora
    )

    repositorio.adicionar(receita)

    resultado = repositorio.listar_por_periodo(
        agora - timedelta(days=1),
        agora + timedelta(days=1)
    )

    assert len(resultado) == 1


def test_recuperar_despesa(repositorio, categoria):
    despesa = Despesa("Aluguel", 1200, categoria)

    repositorio.adicionar(despesa)

    resultado = repositorio.obter(despesa.id)

    assert isinstance(resultado, Despesa)
    assert resultado.tipo == "despesa"



def test_lancamento_permanece_apos_reabrir_banco(tmp_path, categoria):
    caminho = tmp_path / "financeiro.db"

    conexao1 = sqlite3.connect(caminho)
    repositorio1 = RepositorioLancamentosSQLite(conexao1)

    receita = Receita("Salário", 3000, categoria)
    repositorio1.adicionar(receita)

    conexao1.close()

    conexao2 = sqlite3.connect(caminho)
    repositorio2 = RepositorioLancamentosSQLite(conexao2)

    resultado = repositorio2.obter(receita.id)

    assert resultado.id == receita.id
    assert resultado.descricao == "Salário"
    assert resultado.valor == 3000

    conexao2.close()
def test_listar_por_conta(repositorio, categoria):
    receita = Receita("Salário", 3000, categoria)
    receita.conta_id = "conta-123"

    despesa = Despesa("Aluguel", 1200, categoria)
    despesa.conta_id = "conta-456"

    repositorio.adicionar(receita)
    repositorio.adicionar(despesa)

    resultado = repositorio.listar_por_conta("conta-123")

    assert len(resultado) == 1
    assert resultado[0].id == receita.id