class Contador:
    contador = 0  # Placar compartilhado por toda a classe

    @classmethod
    def inc(cls):
        cls.contador += 1  # Soma 1 direto no placar, sem precisar criar objeto
        return cls.contador

    @classmethod
    def dec(cls):
        cls.contador -= 1  # Tira 1 do placar compartilhado
        return cls.contador


print(Contador.inc())      # Sobe para 1
print(Contador.inc())      # Sobe para 2
print(Contador.dec())      # Volta para 1
print(Contador.dec())      # Volta para 0
print(Contador.contador)   # Confere o valor final no placar