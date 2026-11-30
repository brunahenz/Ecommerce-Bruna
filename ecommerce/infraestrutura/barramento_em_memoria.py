from collections import defaultdict
from ecommerce.aplicacao.barramento_eventos import BarramentoEventos


class BarramentoEmMemoria(BarramentoEventos):

    def __init__(self):
        self._handlers = defaultdict(list)

    def inscrever(self, tipo_evento, handler):
        self._handlers[tipo_evento].append(handler)

    def publicar(self, evento):
        for handler in self._handlers[type(evento)]:
            handler(evento)