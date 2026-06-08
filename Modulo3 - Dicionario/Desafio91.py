from random import randint
from time import sleep

lista = []
dicionario = dict()

for c in range(1,5):
    dicionario["jogador"] = f'jogador {c}'
    dicionario["dado"] = randint(1,6)
    lista.append(dicionario.copy())

for c in lista:
    print(f'O jogador {c["jogador"]} tirou {c["dado"]}')
    sleep(1)

ranking = sorted(lista, key=lambda x:x["dado"], reverse=True)

for i, c in enumerate(ranking, start=1):
    print(f'{i}º lugar: {c["jogador"]} com {c["dado"]}')
    sleep(1)    