from functools import reduce

# funções lambda = funções anonimas
# serve pra criar funções pequenas e simples
# que podem ser passadas como parametros para outras funções

alunos = [
    {'nome': 'João', 'nota': 8.5},
    {'nome': 'Maria', 'nota': 9.0},
    {'nome': 'Pedro', 'nota': 7.5},
    {'nome': 'Ana', 'nota': 8.0},
    {'nome': 'Carlos', 'nota': 8.5}
]

aluno_aprovado = lambda aluno: aluno['nota'] >= 8.0
# aluno_honra = lambda aluno: aluno['nota'] >= 9.0
obter_nota = lambda aluno: aluno['nota']
somar = lambda a, b: a + b

print(obter_nota(alunos[2]))

# filtra só pelos true
alunos_aprovados = list(filter(aluno_aprovado, alunos))
notas_alunos_aprovados = list(map(obter_nota, alunos_aprovados))
# tive que converte pra list pq não estava funcionando sem
total = reduce(somar, notas_alunos_aprovados, 0)

print(notas_alunos_aprovados)
print(total)

print(total / len(alunos_aprovados))