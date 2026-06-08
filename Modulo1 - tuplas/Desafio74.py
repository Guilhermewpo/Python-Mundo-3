from random import randint
numeros = []

for c in range(0,5):
    randomizar = randint(1,100)
    numeros.append(randomizar)

numeros = tuple(numeros)

print(numeros)
print(f'o maior numero da tupla é: {max(numeros)}\nO menor numero da tupla é: {min(numeros)}' )