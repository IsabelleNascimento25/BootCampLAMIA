nums = [1, 2, 3 ]
print(type(nums))

nums.append(3)
nums.append(4)
nums.append(500)
print(len(nums))
# append = sempre adiciona ao final

nums[3] = 100
nums.insert(0, -200)
# insert = adiciona em uma posição específica
# esse 0 faz ele ir na posicao do comeco da lista


print(nums[5])
# seleciona o numero pelo indice
print(nums[-1])
# faz de tras para frente
print(nums[-2])
print(nums)