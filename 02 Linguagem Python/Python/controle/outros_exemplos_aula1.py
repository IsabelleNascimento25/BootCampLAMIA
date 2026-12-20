
pessoas = ['Will', 'Leh']
adj = ['Teimoso', 'Inteligente']

for p in pessoas:  # Combina cada pessoa com todos os adjetivos (produto cartesiano)
    for a in adj:
        print(f'{p} é {a}')

for i in [1, 2, 3]:
    pass  # Bloco vazio válido para manter a estrutura sem executar nada

for i in range(1, 11):
    if i % 2:  # Resto diferente de 0 indica ímpar; ignora o restante do ciclo
        continue
    print(i, end=' ')

for i in range(1, 11):
    if i == 5:  # Interrompe o laço por completo ao atingir 5
        break
    print(i)

print('Fim!')