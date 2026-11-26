from datetime import datetime, timedelta

from ecommerce.dominio.categoria import Categoria
from ecommerce.dominio.receita import Receita
from ecommerce.infraestrutura.repositorios.lancamentos_memoria import (
    RepositorioLancamentosMemoria,
)
from ecommerce.aplicacao.cadastrar_lancamento import CadastrarLancamento
from ecommerce.aplicacao.consultar_lancamento import ConsultarLancamento
from ecommerce.aplicacao.listar_lancamentos import ListarLancamentos
from ecommerce.aplicacao.listar_lancamentos_por_conta import (
    ListarLancamentosPorConta,
)
from ecommerce.aplicacao.listar_lancamentos_por_periodo import (
    ListarLancamentosPorPeriodo,
)
from ecommerce.aplicacao.atualizar_lancamento import AtualizarLancamento
from ecommerce.aplicacao.remover_lancamento import RemoverLancamento


def criar_lancamento():
    return Receita(
        "Salário",
        3000,
        Categoria("Trabalho"),
    )


def test_cadastrar_lancamento():
    repositorio = RepositorioLancamentosMemoria()
    caso_de_uso = CadastrarLancamento(repositorio)
    lancamento = criar_lancamento()

    resultado = caso_de_uso.executar(lancamento)

    assert resultado == lancamento
    assert repositorio.obter(lancamento.id) == lancamento


def test_consultar_lancamento():
    repositorio = RepositorioLancamentosMemoria()
    lancamento = criar_lancamento()
    repositorio.adicionar(lancamento)

    caso_de_uso = ConsultarLancamento(repositorio)

    assert caso_de_uso.executar(lancamento.id) == lancamento


def test_listar_lancamentos():
    repositorio = RepositorioLancamentosMemoria()
    lancamento = criar_lancamento()
    repositorio.adicionar(lancamento)

    caso_de_uso = ListarLancamentos(repositorio)

    assert lancamento in caso_de_uso.executar()


def test_listar_lancamentos_por_conta():
    repositorio = RepositorioLancamentosMemoria()
    lancamento = criar_lancamento()
    lancamento.conta_id = "conta-1"
    repositorio.adicionar(lancamento)

    caso_de_uso = ListarLancamentosPorConta(repositorio)

    assert caso_de_uso.executar("conta-1") == [lancamento]


def test_listar_lancamentos_por_periodo():
    repositorio = RepositorioLancamentosMemoria()
    lancamento = criar_lancamento()
    repositorio.adicionar(lancamento)

    caso_de_uso = ListarLancamentosPorPeriodo(repositorio)

    inicio = datetime.now() - timedelta(days=1)
    fim = datetime.now() + timedelta(days=1)

    assert lancamento in caso_de_uso.executar(inicio, fim)


def test_atualizar_lancamento():
    repositorio = RepositorioLancamentosMemoria()
    lancamento = criar_lancamento()
    repositorio.adicionar(lancamento)

    lancamento.descricao = "Salário atualizado"

    caso_de_uso = AtualizarLancamento(repositorio)
    resultado = caso_de_uso.executar(lancamento)

    assert resultado.descricao == "Salário atualizado"
    assert repositorio.obter(lancamento.id).descricao == "Salário atualizado"


def test_remover_lancamento():
    repositorio = RepositorioLancamentosMemoria()
    lancamento = criar_lancamento()
    repositorio.adicionar(lancamento)

    caso_de_uso = RemoverLancamento(repositorio)
    caso_de_uso.executar(lancamento.id)

    assert repositorio.listar() == []