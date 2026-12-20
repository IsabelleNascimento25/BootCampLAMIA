from operacoes_aula2 import morango, beijinho, chocolate, rodar_operacoes


def mostrar_resumo():
    morango.exibir_informacoes()
    beijinho.exibir_informacoes()
    chocolate.exibir_informacoes()

def menu_resumo():
    while True:
        print("1 - Rodar operações (desconto e vendas)")
        print("2 - Mostrar resumo do estoque")
        print("3 - Rodar tudo")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            rodar_operacoes()
        elif opcao == "2":
            mostrar_resumo()
        elif opcao == "3":
            rodar_operacoes()
            mostrar_resumo()
        elif opcao == "4":
            print("Saiu do menu.")
            break
        else:
            print("Opção inválida.")

# Só roda o menu quando este arquivo é executado direto (botão play)
if __name__ == "__main__":
    menu_resumo()
