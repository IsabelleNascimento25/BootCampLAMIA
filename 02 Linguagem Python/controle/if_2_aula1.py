# Valores avaliados como True ou False
a = 'valor' # conteúdo considerada True
a = 0 # zero é considerado False
a = -0.0001 # zero é considerado True
a = '' # vazia False
a = ' ' # String contendo espaço não está vazia,True

if a:
    print('existe')
else:
    print('não existe ou zero ou vazio...')