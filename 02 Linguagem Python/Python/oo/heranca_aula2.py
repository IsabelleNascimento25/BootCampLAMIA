class Carro:
    def __init__(self):
        self.__velocidade = 0  
        # Esconde a velocidade para evitar alterações diretas

    @property
    def velocidade(self):
        return self.__velocidade  
    # Permite ler a velocidade com segurança

    def acelerar(self):
        self.__velocidade += 5  
        # Sobe o ponteiro em 5 km/h
        return self.__velocidade

    def frear(self):
        self.__velocidade -= 5  
        # Tira 5 km/h do embalo
        return self.__velocidade


class Gol(Carro):
    pass  # Herda tudo do Carro sem mudar o comportamento


class Jetta(Carro):
    def acelerar(self):
        super().acelerar()  # Pede ao Carro o primeiro empurrão
        return super().acelerar()  # Repete para ganhar o dobro do ritmo


c1 = Jetta()
print(c1.acelerar())  # Vai a 10
print(c1.acelerar())  # Vai a 20
print(c1.acelerar())  # Vai a 30
print(c1.frear())     # Cai para 25
print(c1.frear())     # Cai para 20
print(c1.frear())     # Cai para 15