
from datetime import datetime

from ecommerce.dominio.repositorios.repositorio_lancamentos import (
    RepositorioLancamentos
)


class RepositorioLancamentosMemoria(RepositorioLancamentos):

    def __init__(self):
        self._lancamentos = {}

    def adicionar(self, lancamento):
        if lancamento.id in self._lancamentos:
            raise ValueError("Já existe um lançamento com esse ID.")

        self._lancamentos[lancamento.id] = lancamento
        return lancamento

    def obter(self, lancamento_id):
        lancamento = self._lancamentos.get(lancamento_id)

        if lancamento is None:
            raise ValueError("Lançamento não encontrado.")

        return lancamento

    def listar(self):
        return list(self._lancamentos.values())

    def listar_por_conta(self, conta_id):
        return [
            lancamento
            for lancamento in self._lancamentos.values()
            if getattr(lancamento, "conta_id", None) == conta_id
        ]

    def listar_por_periodo(self, inicio: datetime, fim: datetime):
        return [
            lancamento
            for lancamento in self._lancamentos.values()
            if inicio <= lancamento.data <= fim
        ]

    def atualizar(self, lancamento):
        if lancamento.id not in self._lancamentos:
            raise ValueError("Lançamento não encontrado.")

        self._lancamentos[lancamento.id] = lancamento
        return lancamento

    def remover(self, lancamento_id):
        if lancamento_id not in self._lancamentos:
            raise ValueError("Lançamento não encontrado.")

        del self._lancamentos[lancamento_id]
