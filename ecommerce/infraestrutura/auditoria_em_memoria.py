from ecommerce.aplicacao.registro_auditoria import RegistroAuditoria


class AuditoriaEmMemoria(RegistroAuditoria):

    def __init__(self):
        self.registros = []

    def registrar(self, mensagem):
        self.registros.append(mensagem)