
import sqlite3
from datetime import datetime

from ecommerce.dominio.categoria import Categoria
from ecommerce.dominio.receita import Receita
from ecommerce.dominio.despesa import Despesa
from ecommerce.dominio.repositorios.repositorio_lancamentos import (
    RepositorioLancamentos
)


class RepositorioLancamentosSQLite(RepositorioLancamentos):

    def __init__(self, conexao: sqlite3.Connection):
        self.conexao = conexao
        self._criar_tabela()

    def _criar_tabela(self):
        self.conexao.execute("""
            CREATE TABLE IF NOT EXISTS lancamentos (
                id TEXT PRIMARY KEY,
                descricao TEXT NOT NULL,
                valor REAL NOT NULL,
                tipo TEXT NOT NULL,
                categoria TEXT NOT NULL,
                data TEXT NOT NULL,
                conta_id TEXT
            )
        """)
        self.conexao.commit()

    def adicionar(self, lancamento):
        try:
            self.conexao.execute("""
                INSERT INTO lancamentos
                (id, descricao, valor, tipo, categoria, data, conta_id)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                lancamento.id,
                lancamento.descricao,
                lancamento.valor,
                lancamento.tipo,
                lancamento.categoria.nome,
                lancamento.data.isoformat(),
                getattr(lancamento, "conta_id", None)
            ))
            self.conexao.commit()
        except sqlite3.IntegrityError as erro:
            raise ValueError("Já existe um lançamento com esse ID.") from erro

        return lancamento

    def _converter_linha(self, linha):
        if linha is None:
            return None

        id, descricao, valor, tipo, categoria_nome, data, conta_id = linha

        categoria = Categoria(categoria_nome)
        data = datetime.fromisoformat(data)

        if tipo == "receita":
            lancamento = Receita(descricao, valor, categoria, data, id)
        elif tipo == "despesa":
            lancamento = Despesa(descricao, valor, categoria, data, id)
        else:
            raise ValueError("Tipo de lançamento desconhecido.")

        if conta_id is not None:
            lancamento.conta_id = conta_id

        return lancamento

    def obter(self, lancamento_id):
        cursor = self.conexao.execute(
            "SELECT * FROM lancamentos WHERE id = ?",
            (lancamento_id,)
        )

        linha = cursor.fetchone()

        if linha is None:
            raise ValueError("Lançamento não encontrado.")

        return self._converter_linha(linha)

    def listar(self):
        cursor = self.conexao.execute(
            "SELECT * FROM lancamentos ORDER BY data"
        )

        return [
            self._converter_linha(linha)
            for linha in cursor.fetchall()
        ]

    def listar_por_conta(self, conta_id):
        cursor = self.conexao.execute(
            "SELECT * FROM lancamentos WHERE conta_id = ? ORDER BY data",
            (conta_id,)
        )

        return [
            self._converter_linha(linha)
            for linha in cursor.fetchall()
        ]

    def listar_por_periodo(self, inicio, fim):
        cursor = self.conexao.execute("""
            SELECT * FROM lancamentos
            WHERE data >= ? AND data <= ?
            ORDER BY data
        """, (inicio.isoformat(), fim.isoformat()))

        return [
            self._converter_linha(linha)
            for linha in cursor.fetchall()
        ]

    def atualizar(self, lancamento):
        cursor = self.conexao.execute("""
            UPDATE lancamentos
            SET descricao = ?, valor = ?, tipo = ?,
                categoria = ?, data = ?, conta_id = ?
            WHERE id = ?
        """, (
            lancamento.descricao,
            lancamento.valor,
            lancamento.tipo,
            lancamento.categoria.nome,
            lancamento.data.isoformat(),
            getattr(lancamento, "conta_id", None),
            lancamento.id
        ))

        if cursor.rowcount == 0:
            self.conexao.rollback()
            raise ValueError("Lançamento não encontrado.")

        self.conexao.commit()
        return lancamento

    def remover(self, lancamento_id):
        cursor = self.conexao.execute(
            "DELETE FROM lancamentos WHERE id = ?",
            (lancamento_id,)
        )

        if cursor.rowcount == 0:
            self.conexao.rollback()
            raise ValueError("Lançamento não encontrado.")

        self.conexao.commit()
