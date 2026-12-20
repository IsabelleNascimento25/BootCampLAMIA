# Como nas horas vagas eu vendo doces eu queria fazer algo que relacionasse com o meu dia a dia, então eu fiz um sistema de gestão de estoque de doces, onde eu posso cadastrar os doces, aplicar descontos, vender e exibir informações sobre eles.
class docinho:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
# O método aplicar_desconto calcula o valor do desconto com base na porcentagem fornecida e subtrai esse valor do preço atual do docinho.
    def aplicar_desconto(self, porcentagem):
        desconto = self.preco * (porcentagem / 100)
        self.preco = self.preco - desconto
# O método vender verifica se a quantidade solicitada está disponível em estoque. Se estiver, ele reduz o estoque e retorna True, indicando que a venda foi realizada com sucesso. Caso contrário, retorna False, indicando que não há estoque suficiente para a venda.
    def vender(self, quantidade):
        if quantidade <= self.estoque:
            self.estoque = self.estoque - quantidade
            return True
        else:
            return False

    def exibir_informacoes(self):
        print(f"Docinho: {self.nome} | Preço: R$ {self.preco:.2f} | Estoque: {self.estoque}")