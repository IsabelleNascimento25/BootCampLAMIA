# Aqui criei uma pratica para coletar os nomes e notas de 5 alunos, calcular a média da turma, identificar o aluno com a maior nota e exibir a situação de cada aluno (Aprovado, Recuperação ou Reprovado).
    
nomes = []
notas = []

# Coleta os dados de 5 alunos usando listas e append()
for i in range(5):
    nome = input(f'Nome do {i + 1}º aluno: ')
    nota = float(input(f'Nota de {nome}: '))
    nomes.append(nome)
    notas.append(nota)

soma_notas = 0
maior_nota = notas[0]
aluno_maior_nota = nomes[0]

print('Situação dos alunos')
for i in range(len(nomes)):
    nome = nomes[i]
    nota = notas[i]
    soma_notas += nota

    # Classificação com operadores relacionais e lógicos
    if nota >= 7:
        situacao = 'Aprovado'
    elif nota >= 5 and nota < 7:
        situacao = 'Recuperação'
    else:
        situacao = 'Reprovado'

    print(f'{nome}: {nota} - {situacao}')

    # Desafio: identifica o aluno com a maior nota
    if nota > maior_nota:
        maior_nota = nota
        aluno_maior_nota = nome

quantidade = len(nomes)
media = soma_notas / quantidade

print('Resumo da turma ')
print(f'Quantidade de alunos: {quantidade}')
print(f'Média da turma: {media:.2f}')
print(f'Maior nota: {aluno_maior_nota} ({maior_nota:.1f})')