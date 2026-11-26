from datetime import datetime

from ecommerce.dominio.lancamento import Lancamento
from ecommerce.dominio.categoria import Categoria


class Despesa(Lancamento):
    def __init__(
        self,
        descricao: str,
        valor: float,
        categoria: Categoria,
        data: datetime = None,
        id: str = None
    ) -> None:
        super().__init__(
            descricao,
            valor,
            "despesa",
            categoria,
            data,
            id
        )

    def aplicar(self, conta) -> None:
        conta.sacar(self.valor)