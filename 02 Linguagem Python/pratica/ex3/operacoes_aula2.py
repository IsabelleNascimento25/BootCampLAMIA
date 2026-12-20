from docinho_aula2 import docinho

morango = docinho("Brigadeiro de morango", 4.50, 20)
beijinho = docinho("Beijinho", 3.50, 15)
chocolate = docinho("Brigadeiro de chocolate", 4.00, 30)


def rodar_operacoes():
    # O método exibir_informacoes exibe o nome, preço e estoque do docinho.
    morango.aplicar_desconto(10)

    venda1 = morango.vender(5)
    venda2 = beijinho.vender(20)
    venda3 = beijinho.vender(10)
    print(f"Venda morango (5): {venda1}")
    print(f"Venda beijinho (20): {venda2}")
    print(f"Venda beijinho (10): {venda3}")
