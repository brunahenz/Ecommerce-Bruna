from ecommerce.dominio.orcamento import Orcamento
from ecommerce.dominio.despesa import Despesa


class NotificarOrcamento:

    def __init__(self, repositorio, orcamentos, notificacoes):
        self.repositorio = repositorio
        self.orcamentos = orcamentos
        self.notificacoes = notificacoes

    def __call__(self, evento):
        if evento.tipo != "despesa":
            return

        lancamentos = self.repositorio.listar()

        for orcamento in self.orcamentos:
            if orcamento.categoria.nome != evento.categoria:
                continue

            despesas = [
                lancamento
                for lancamento in lancamentos
                if isinstance(lancamento, Despesa)
                and lancamento.categoria.nome == evento.categoria
            ]

            atualizado = Orcamento(
                orcamento.categoria,
                orcamento.limite,
                despesas
            )

            if atualizado.estourou_limite():
                mensagem = (
                    f"Orçamento da categoria {evento.categoria} "
                    f"excedido! Total gasto: "
                    f"R$ {atualizado.total_gasto():.2f}"
                )

                if mensagem not in self.notificacoes:
                    self.notificacoes.append(mensagem)