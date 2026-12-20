def soma(*nums):  
    # Recebe vários argumentos posicionais em uma tupla
    total = 0
    for n in nums:  
    # Soma todos os valores recebidos
        total += n
    return total

 
def resultado_final(**kwargs): #** empacota argumentos nomeados (chave=valor) em um dict
# Recebe argumentos nomeados em um dicionário
    status = 'aprovado' if kwargs['nota'] >= 7 else 'reprovado' 
# Acessa a chave 'nota'
    return f'{kwargs["nome"]} foi {status}' 
# Acessa a chave 'nome'