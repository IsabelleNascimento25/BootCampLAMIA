# Aqui criei uma prática para cadastrar produtos, armazenando o nome, preço e categoria de cada produto.
# O programa permite cadastrar vários produtos até digitar "encerrar", exibir os itens com suas categorias e calcular o valor total.

produtos = {}       # Dict: {nome: preco}
categorias = set()  # Conj

while True:
    print('1 - Cadastrar produto')
    print('2 - Mostrar itens e categorias')
    print('4 - Sair')
    opcao = input('Escolha uma opção: ')

    if opcao == '4':
        break
    elif opcao == '1':
        while True:
            nome = input('Nome do produto (ou "encerrar" para voltar ao menu): ')
            # tive que colocar essa parte de encerrar porque ele pedia para entrar no menu sempre que cadastrava um produto, então coloquei essa opção para voltar ao menu sem precisar cadastrar outro produto.
            if nome == 'encerrar':
                break

            preco = float(input(f'Preço de {nome} (R$): '))
            categoria = input(f'Categoria de {nome}: ')

            produtos[nome] = preco
            categorias.add(categoria)
    elif opcao == '2':
        total = 0.0
        print('Produtos cadastrados')
        for nome, preco in produtos.items():
            if preco > 50:
                faixa = 'Acima de R$ 50'
            else:
                faixa = 'Até R$ 50'
            print(f'{nome}: R$ {preco} ({faixa})')
            total += preco

        print('Categorias e resumo')
        print(f'Categorias: {categorias}')
        print(f'Total de produtos: {len(produtos)}')
        print(f'Valor total: R$ {total}')
    else:
        print('Opção inválida.')