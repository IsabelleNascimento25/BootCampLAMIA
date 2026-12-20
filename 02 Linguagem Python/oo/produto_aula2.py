

class Produto:
    def __init__(self, nome: str, preco: float, estoque: int):
        self.nome = nome        # Guarda o nome de cada item
        self.preco = preco      # Guarda o preço atual
        self.estoque = estoque  # Guarda quantas unidades existem

    def aplicar_desconto(self, porcentagem: float):
        self.preco -= self.preco * (porcentagem / 100)  # Reduz o preço na porcentagem pedida

    def vender(self, quantidade: int):
        if quantidade <= self.estoque:  # Só vende se tiver saldo suficiente
            self.estoque -= quantidade  # Dá baixa no estoque
            return True
        else:
            return False  # Cancela a venda sem mexer no saldo


p1 = Produto("Notebook", 4000.00, 10)  # Cria o primeiro produto na prateleira
p1.aplicar_desconto(10)                # Aplica 10% de desconto antes da venda

if p1.vender(2):  # Confirma se deu para vender 2 unidades
    print(f"Venda realizada. {p1.nome} em estoque: {p1.estoque}. Preço unitário: R$ {p1.preco:.2f}")