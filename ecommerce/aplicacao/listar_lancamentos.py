class ListarLancamentos:

    def __init__(self, repositorio):
        self.repositorio = repositorio

    def executar(self):
        return self.repositorio.listar()