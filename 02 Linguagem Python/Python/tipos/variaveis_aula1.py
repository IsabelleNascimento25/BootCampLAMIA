a = 3
b = 4.4

print(a + b)

texto = "Sua idade é: "
idade = 23
# ERRADO POR CAUSA DA CONCATENAÇÃO DE TIPOS
# print (texto + idade)
print (texto + str(idade))
# marcar a string

# usando o f: (formatted string literal ou string formatada) 
# - informação pega do google
print (f"{texto} {idade}")

saudacao = "Bom dia!"
print (3*saudacao)
# multiplica 3 vezes o bom dia

PI = 3.14
raio = float(input ("Informe o raio do circulo: "))
# float = para numeros flutuantes
# int = num inteiros
area = PI * pow(raio, 2)
# pow = eleva um número à potência de outro 
# - informação pega do google

# mostra tipo
# print(type(raio))
print (f"Área do circulo: {area}m2.")