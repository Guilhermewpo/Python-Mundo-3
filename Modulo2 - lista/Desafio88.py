from random import randint
from time import sleep

lista = []
jogos = []
lista.append(jogos)

print('+='*23)
qnt = int(input('Digite quantos jogos você quer que eu sorteie: '))
print('+='*23)
for n in range(0,qnt):
    for palpites in range(0,6):
        jogos.append(randint(1,60))

    print(f'Jogo {n+1}: {lista}')
    jogos.clear()


