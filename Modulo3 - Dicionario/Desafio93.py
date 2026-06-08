lista = []
dicionario = dict()
soma = 0
dicionario["nome"] = input('Digite o nome do jogador: ')
partidas = int(input(f'Digite quantas partidas {dicionario["nome"]} jogou: '))

for c in range(1,partidas+1):
    goleada = int(input(f'Quantos gols na partida {c}? '))
    soma += goleada
    lista.append(goleada)
    dicionario["gols"] = lista
    dicionario["total"] = soma
    

print(dicionario)
print('-='*20)
for k, v in dicionario.items():
    print(f'O campo {k} tem o valor {v}')
print('-='*20)
print(f'O jogador jogou {partidas} partidas.')
for c in range(1,partidas+1):
    print(f'Na partida {c}, fez {lista[c-1]} gols.')

print(f'Foi um total de {dicionario["total"]} gols.')