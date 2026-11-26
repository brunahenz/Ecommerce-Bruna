class ListarLancamentosPorConta:

    def __init__(self, repositorio):
        self.repositorio = repositorio

    def executar(self, conta_id):
        return self.repositorio.listar_por_conta(conta_id)