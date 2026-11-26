class ListarLancamentosPorPeriodo:

    def __init__(self, repositorio):
        self.repositorio = repositorio

    def executar(self, inicio, fim):
        return self.repositorio.listar_por_periodo(inicio, fim)