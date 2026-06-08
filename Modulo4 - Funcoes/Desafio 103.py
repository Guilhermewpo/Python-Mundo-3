def ficha(nome='<Desconhecido>', gols=0):

    if nome == '':
        nome = '<Desconhecido>'
    if gols == '':
        gols = 0

    return f'O jogador {nome} fez {gols} gol(s) no campeonato'


nome_j = input('Digite o nome do jogador: ')
gols_j = input('Quantos gols ele fez: ')

print(ficha(nome_j,gols_j))