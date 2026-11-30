from ecommerce.dominio.eventos import LancamentoRegistrado


class CadastrarLancamento:

    def __init__(self, repositorio, barramento=None):
        self.repositorio = repositorio
        self.barramento = barramento

    def executar(self, lancamento):
        resultado = self.repositorio.adicionar(lancamento)

        if self.barramento:
            evento = LancamentoRegistrado(
                lancamento_id=str(lancamento.id),
                descricao=lancamento.descricao,
                valor=lancamento.valor,
                tipo=lancamento.tipo,
                categoria=lancamento.categoria.nome,
                data=lancamento.data
            )
            self.barramento.publicar(evento)

        return resultado