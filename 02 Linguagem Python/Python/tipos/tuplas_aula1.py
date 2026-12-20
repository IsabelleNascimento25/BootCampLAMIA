# tuplas = nao podem ser mutaveis
nomes = ('Ana', 'Bia', 'Gui', 'Leo', 'Ana')

# Retorna se bia tem na tupla nomes
print('Bia' in nomes)  

# igual a lista voce consegue acessar por indices
print(nomes[0])


print(nomes[1:3])
# vai do indice 1 ate o 3, mas nao inclui o 3
print(nomes[1:-1])
# mesma coisa porem o -1 faz ele ir de tras para frente
print(nomes[2:])
# vai do indice 2 ate o final 
print(nomes[:-2])
# vai do inicio ate o indice -2, mas nao inclui o -2
x = ('Bia')
print(type(x)) 

print(len(nomes))
# le a quantidade dos nomes
print(type(nomes))
print(nomes)