class CadastrarLancamento:

    def __init__(self, repositorio):
        self.repositorio = repositorio

    def executar(self, lancamento):
        return self.repositorio.adicionar(lancamento)