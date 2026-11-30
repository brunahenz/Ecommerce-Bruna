class AuditarLancamento:

    def __init__(self, auditoria):
        self.auditoria = auditoria

    def __call__(self, evento):
        mensagem = (
            f"Lançamento registrado: {evento.lancamento_id} - "
            f"{evento.descricao} - R$ {evento.valor:.2f}"
        )

        self.auditoria.registrar(mensagem)