from time import sleep

lista = []

while True:
    try:
        numero = int(input('Digite um valor inteiro: '))
    except ValueError:
        print('Digite um numero inteiro!')
        continue

    if len(lista) == 0:
        lista.append(numero)

    elif numero in (lista):
        print('Digite outro numero! Este ja esta na lista')

    else:
        lista.append(numero)
    while True:
        continuar = input('Deseja continuar?[S/N]: ').lower()

        if continuar in ('s','sim'):
            break
        elif continuar in ('n','não','nao'):
            print('Encerrando...')
            sair = True
            break
        else:
            print('Digite ''S'' para continuar ou ''N'' para sair.')
    if 'sair' in locals() and sair:
        sleep(2)
        break

print(sorted(lista))