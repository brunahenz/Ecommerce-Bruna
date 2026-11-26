class ConsultarLancamento:

    def __init__(self, repositorio):
        self.repositorio = repositorio

    def executar(self, lancamento_id):
        return self.repositorio.obter(lancamento_id)