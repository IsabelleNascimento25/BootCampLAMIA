# Exercício de while: acumulador, contador e condição de parada por sentinela

total = 0
nota = 0
qtde = 0

while nota != -1:  # Repete até o usuário digitar -1 (sentinela de saída)
    nota = float(input('Informe o numero ou -1 para sair: '))

    if nota != -1:  # Descarta o valor de saída para não enviesar a média
        qtde += 1
        total += nota

print(f'A media da turma é: {total/qtde}')  # Atenção: gera ZeroDivisionError se qtde for 0