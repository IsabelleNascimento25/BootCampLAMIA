b1 = True
b2 = False
b3 = True

print(b1 and b2 and b3)  
# Verdadeiro apenas se todos forem True
print(b1 or b2 or b3)    
# Verdadeiro se pelo menos um for True
print(b1 != b2)          
# XOR (diferença entre booleanos)

print(not b1)
print(not b2)

print(b1 and not b2 and b3)

x = 3
y = 4
print(b1 and not b2 and x < y)  
# Combina lógica e comparação