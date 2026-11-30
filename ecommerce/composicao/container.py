
import sqlite3

from ecommerce.infraestrutura.repositorios.lancamentos_memoria import (
    RepositorioLancamentosMemoria,
)
from ecommerce.infraestrutura.repositorios.lancamentos_sqlite import (
    RepositorioLancamentosSQLite,
)

from ecommerce.aplicacao.cadastrar_lancamento import CadastrarLancamento
from ecommerce.aplicacao.consultar_lancamento import ConsultarLancamento
from ecommerce.aplicacao.listar_lancamentos import ListarLancamentos
from ecommerce.aplicacao.listar_lancamentos_por_conta import (
    ListarLancamentosPorConta,
)
from ecommerce.aplicacao.listar_lancamentos_por_periodo import (
    ListarLancamentosPorPeriodo,
)
from ecommerce.aplicacao.atualizar_lancamento import AtualizarLancamento
from ecommerce.aplicacao.remover_lancamento import RemoverLancamento

from ecommerce.leitor import CriadorLeitor
from ecommerce.importador import CriadorImportador
from ecommerce.exportador_relatorio import (
    ExportadorCSV,
    ExportadorHTML,
)
from ecommerce.servico_importacao import ServicoImportacao
from ecommerce.infraestrutura.barramento_em_memoria import BarramentoEmMemoria
from ecommerce.dominio.eventos import LancamentoRegistrado
from ecommerce.aplicacao.handlers.auditar_lancamento import AuditarLancamento
from ecommerce.infraestrutura.auditoria_em_memoria import AuditoriaEmMemoria

from ecommerce.aplicacao.handlers.notificar_lancamento import NotificarOrcamento
from ecommerce.dominio.orcamento import Orcamento

class Container:

    def __init__(
        self,
        tipo="memoria",
        caminho_banco="financeiro.db",
        formato_relatorio="csv",
    ):
        # Escolha do repositório
        if tipo == "memoria":
            self.repositorio = RepositorioLancamentosMemoria()

        elif tipo == "sqlite":
            self.conexao = sqlite3.connect(caminho_banco)
            self.repositorio = RepositorioLancamentosSQLite(
                self.conexao
            )

        else:
            raise ValueError("Tipo de armazenamento inválido.")

        self.barramento = BarramentoEmMemoria()
        self.auditoria = AuditoriaEmMemoria()

        self.orcamentos = []
        self.notificacoes = []

        self.barramento.inscrever(
    LancamentoRegistrado,
    AuditarLancamento(self.auditoria)
)

        self.barramento.inscrever(
    LancamentoRegistrado,
    NotificarOrcamento(
        self.repositorio,
        self.orcamentos,
        self.notificacoes
    )
)

        # Casos de uso do Módulo 5
        self.cadastrar_lancamento = CadastrarLancamento(self.repositorio, self.barramento)
        self.consultar_lancamento = ConsultarLancamento(self.repositorio)
        self.listar_lancamentos = ListarLancamentos(self.repositorio)
        self.listar_por_conta = ListarLancamentosPorConta(self.repositorio)
        self.listar_por_periodo = ListarLancamentosPorPeriodo(self.repositorio)
        self.atualizar_lancamento = AtualizarLancamento(self.repositorio)
        self.remover_lancamento = RemoverLancamento(self.repositorio)
        

        # Exportador do Módulo 4
        if formato_relatorio == "csv":
            exportador = ExportadorCSV()

        elif formato_relatorio == "html":
            exportador = ExportadorHTML()

        else:
            raise ValueError(
                f"Formato de relatório não suportado: {formato_relatorio}"
            )

        # Serviço de importação com dependências injetadas
        self.servico_importacao = ServicoImportacao(
            criador_leitor=CriadorLeitor,
            criador_importador=CriadorImportador,
            exportador=exportador,
        )
