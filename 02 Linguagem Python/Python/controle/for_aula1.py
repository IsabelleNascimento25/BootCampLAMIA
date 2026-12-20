
for i in range(10):  # Sequência de 0 até 9
    print(i)

for i in range(1, 11):  # Intervalo de 1 a 10 (fim exclusivo)
    print(i)

for i in range(1, 100, 7):  # Avança de 7 em 7 até o limite
    print(i)

for i in range(20, 0, -3):  # Contagem decrescente de 3 em 3
    print(i)

nums = [2, 4, 6, 8]
for n in nums:  # Percorre os itens da lista
    print(n, end=' ')

texto = 'Python é muito massa!'
for letra in texto:  # Lê cada caractere da string
    print(letra, end=' ')

for n in {1, 2, 3, 4, 4, 4}:  # Conjunto ignora duplicatas na iteração
    print(n, end=' ')

produto = {
    'Nome': 'Caneta',
    'Preco': 8.00,
    'desc': 0.5
}

for atrib in produto:  # Itera pelas chaves e busca o valor
    print(atrib, produto[atrib])

for atrib, valor in produto.items():  # Desempacota chave e valor juntos
    print(atrib, valor)

for atrib in produto.values():  # Percorre valores (aqui repete o último 'valor')
    print(valor, end=' ')

for atrib in produto.keys():  # Lista apenas as chaves do dict
    print(atrib, end=' ')