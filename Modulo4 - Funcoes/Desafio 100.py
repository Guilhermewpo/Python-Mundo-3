import random
lista = []
numeros = 1,2,3,4,5,6,7,8,9,10

def sorteia(valores,quantidade):
    for c in range(quantidade):
        lista.append(random.choice(valores))
    return lista

sorteado = sorteia(numeros,5)

def somaPar():
    sorteado
    soma = 0
    for c, k in enumerate(sorteado):
        if k % 2 == 0:
            soma += k
    return(soma)


print(f'Sorteando 5 números da lista: {sorteado}, PRONTO! ')
print(f'Somando os valores pares de {sorteado}, temos: {somaPar()}')