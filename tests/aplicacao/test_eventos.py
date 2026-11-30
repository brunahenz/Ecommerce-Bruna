from ecommerce.composicao.container import Container
from ecommerce.dominio.categoria import Categoria
from ecommerce.dominio.receita import Receita
from ecommerce.dominio.despesa import Despesa
from ecommerce.dominio.orcamento import Orcamento


def test_cadastro_de_receita_gera_registro_de_auditoria():
    container = Container("memoria")

    receita = Receita(
        descricao="Salário",
        valor=2500.00,
        categoria=Categoria("Trabalho")
    )

    container.cadastrar_lancamento.executar(receita)

    assert len(container.auditoria.registros) == 1
    assert "Salário" in container.auditoria.registros[0]
    assert "2500.00" in container.auditoria.registros[0]
    
def test_lancamento_excedendo_orcamento_gera_notificacao():
    container = Container("memoria")

    categoria = Categoria("Alimentação")

    orcamento = Orcamento(categoria, 100.00)
    container.orcamentos.append(orcamento)

    despesa = Despesa(
        descricao="Compras do mercado",
        valor=150.00,
        categoria=categoria
    )

    container.cadastrar_lancamento.executar(despesa)

    assert len(container.notificacoes) == 1
    assert "Alimentação" in container.notificacoes[0]
    assert "150.00" in container.notificacoes[0]