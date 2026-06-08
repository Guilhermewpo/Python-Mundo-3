lista_main = []
lista_goleada = []
dicionario = dict()
soma_gols = 0

while True:

    dicionario["nome"] = input('Digite o nome do jogador: ')
    partidas = int(input(f'Digite quantas partidas {dicionario["nome"]} jogou: '))

    soma_gols = 0
    for c in range(1,partidas+1):
        goleada = int(input(f'Quantos gols na partida {c}? '))
        soma_gols += goleada
        lista_goleada.append(goleada)
        dicionario["gols"] = lista_goleada.copy()
        dicionario["total"] = soma_gols
    lista_goleada.clear()
    lista_main.append(dicionario.copy())

    while True:
        dsj = input('Deseja continuar?[S/N]: ').lower()

        if dsj in ('s','sim'):
            break
        elif dsj in ('n','não','nao'):
            sair = True
            break
        else:
            print('Digite SIM pra continuar ou NÃO pra sair')

    if 'sair' in locals() and sair:
        break


print(f'{"CD.":<4}{"NOME":<15}{"GOLS":<16}{"TOTAL":>4}')

for c,jogadores in enumerate(lista_main):
    print(f'{c:<4}{jogadores["nome"]:<15}{str(jogadores["gols"]):<16}{jogadores["total"]:>4}')

while True:
    q = int(input('Mostrar dados de qual jogador?(999 para parar) '))
    if q == 999:
        break
    print(f'Mostrando os dados do jogador: {lista_main[q]["nome"]}')
    for c in range(0,len(lista_main[q]["gols"])):
        print(f'Na {c+1}º partida fez {lista_main[q]["gols"][c]} gols.')

