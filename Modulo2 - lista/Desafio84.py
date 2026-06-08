from time import sleep
lista = list()
pessoas = list()

cont = 0
while True:

    pessoas.append(str(input('Digite seu nome: ')))
    try:
        pessoas.append(float(input('Digite o eu peso: ')))
    except ValueError:
        print('Digite o valor correto')
        continue
    lista.append(pessoas[:])
    pessoas.clear()
    cont += 1
    while True:
        continua = input('Você deseja continuar?[S/N]: ').lower()
        if continua in ('s','sim'):
            break
        elif continua in ('n','não','nao'):
            sair = True
            break
        else:
            print('Digite SIM para continuar e NÃO para encerrar.')

    if 'sair' in locals() and sair:
        print('Encerrando...')
        sleep(1)
        break
print('Pessoas mais pesadas: \n')
for p in lista:
    if p[1] >= 70:
        print(f'{p[0]}, esta pesando {p[1]}')
print('\nPessoas mais leves\n')

for p in lista:
    if p[1] < 70:
        print(f'{p[0]}, esta pesando {p[1]}')