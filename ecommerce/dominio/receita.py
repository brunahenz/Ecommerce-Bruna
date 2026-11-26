from datetime import datetime

from ecommerce.dominio.lancamento import Lancamento
from ecommerce.dominio.categoria import Categoria


class Receita(Lancamento):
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
            "receita",
            categoria,
            data,
            id
        )

    def aplicar(self, conta) -> None:
        conta.depositar(self.valor)