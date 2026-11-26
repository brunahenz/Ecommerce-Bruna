
from abc import ABC, abstractmethod


class RepositorioLancamentos(ABC):

    @abstractmethod
    def adicionar(self, lancamento):
        pass

    @abstractmethod
    def obter(self, lancamento_id):
        pass

    @abstractmethod
    def listar(self):
        pass

    @abstractmethod
    def listar_por_conta(self, conta_id):
        pass

    @abstractmethod
    def listar_por_periodo(self, inicio, fim):
        pass

    @abstractmethod
    def atualizar(self, lancamento):
        pass

    @abstractmethod
    def remover(self, lancamento_id):
        pass

