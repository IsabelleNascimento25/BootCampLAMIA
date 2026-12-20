def soma(a, b):
    return a + b


somar = soma  # Guarda a função em outra variável
print(somar(3, 4))


def operacao_binaria(fn, op1, op2):  

# Recebe uma função (fn) e executa com os valores
    return fn(op1, op2)


resultado = operacao_binaria(soma, 13, 48)
print(resultado)


def soma_parcial(a):
    # Etapas pesadas simuladas antes de retornar a função
    def concluir_soma(b):     # Lembra do valor de 'a' e espera 'b' para somar
        return a + b
    return concluir_soma


fn = soma_parcial(10)  
 # Prepara a soma fixando o 10
resultado_final = fn(5) 
# Executa a parte final com 5
print(resultado_final)