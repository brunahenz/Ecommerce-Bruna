from abc import ABC, abstractmethod


class BarramentoEventos(ABC):

    @abstractmethod
    def inscrever(self, tipo_evento, handler):
        pass

    @abstractmethod
    def publicar(self, evento):
        pass