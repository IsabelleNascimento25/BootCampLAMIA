nota = float(input('Informe a nota do aluno: '))
# o input 
comportado = True if input('Comportado (y/n): ') == 'y' else False
# o operador ternário é usado para definir se o aluno é comportado ou não com base na entrada do usuário.
if nota >= 9 and comportado:
    print('Duas palavras: Para bens! :P')
    print('Quadro de Honra')
#elif nota >= 9 and not comportado:
elif nota >= 7:
    print('Aprovado')
# elif nota >= 5:
else:
    print('REPROVADO')

print(nota)