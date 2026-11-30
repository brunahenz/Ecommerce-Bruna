
from datetime import datetime

from ecommerce.composicao.container import Container
from ecommerce.dominio.categoria import Categoria
from ecommerce.dominio.receita import Receita
from ecommerce.dominio.despesa import Despesa


def executar():
    container = Container(tipo="sqlite")

    try:
        while True:
            print("\n========== MEU FINANCEIRO ==========")
            print("1 - Cadastrar receita")
            print("2 - Cadastrar despesa")
            print("3 - Listar lançamentos")
            print("4 - Consultar lançamento")
            print("5 - Ver notificações")
            print("0 - Sair")
            print("====================================")

            opcao = input("Escolha uma opção: ")

            try:
                if opcao in ("1", "2"):
                    descricao = input("Descrição: ")
                    valor = float(input("Valor: R$ "))
                    nome_categoria = input("Categoria: ")
                    data = datetime.strptime(
                        input("Data (AAAA-MM-DD): "),
                        "%Y-%m-%d"
                    )

                    categoria = Categoria(nome_categoria)

                    if opcao == "1":
                        lancamento = Receita(
                            descricao, valor, categoria, data
                        )
                    else:
                        lancamento = Despesa(
                            descricao, valor, categoria, data
                        )

                    container.cadastrar_lancamento.executar(lancamento)
                    print("\nLançamento cadastrado com sucesso!")

                elif opcao == "3":
                    lancamentos = container.listar_lancamentos.executar()

                    if not lancamentos:
                        print("\nNenhum lançamento cadastrado.")
                    else:
                        print("\n========== LANÇAMENTOS ==========")

                        for item in lancamentos:
                            print(f"ID: {item.id}")
                            print(f"Tipo: {item.tipo}")
                            print(f"Descrição: {item.descricao}")
                            print(f"Valor: R$ {item.valor:.2f}")
                            print(f"Categoria: {item.categoria.nome}")
                            print(f"Data: {item.data}")
                            print("---------------------------------")

                elif opcao == "4":
                    identificador = input("Informe o ID: ")

                    lancamento = (
                        container.consultar_lancamento.executar(
                            identificador
                        )
                    )

                    if lancamento:
                        print(lancamento)
                    else:
                        print("Lançamento não encontrado.")

                elif opcao == "5":
                    if container.notificacoes:
                        for notificacao in container.notificacoes:
                            print(notificacao)
                    else:
                        print("Nenhuma notificação disponível.")

                elif opcao == "0":
                    print("Encerrando o Meu Financeiro...")
                    break

                else:
                    print("Opção inválida.")

            except (ValueError, TypeError, AttributeError) as erro:
                print(f"Não foi possível realizar a operação: {erro}")

    finally:
        if hasattr(container, "conexao"):
            container.conexao.close()


if __name__ == "__main__":
    executar()
