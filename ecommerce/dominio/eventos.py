
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class LancamentoRegistrado:
    """Representa o fato de que um lançamento foi registrado."""

    lancamento_id: str
    descricao: str
    valor: float
    tipo: str
    categoria: str
    data: datetime
