from time import sleep
parar = False
lista = []

def maior(*valores): 
    print(f'\nOs valores digitados foram:',end=' ')
    for c, k in enumerate(lista):
        print(f'{k}',end=' ', flush='True')
        sleep(0.5)
    print(f'\nForam analisados {len(lista)} valores.')
    print(f'O maior valor foi: {max(lista)}\n')
    

def dsj():
    while True:
        continuar = input('Deseja continuar ?[S/N]: ').upper().strip()
        if continuar in ('S','SIM'):
            return False
        elif continuar in('N','NÃO','NAO'):
            return True
        else:
            print('[ERRO], digite S ou N')

while True:
    try:
        valor = int(input('Digite um valor: '))
    except ValueError:
        sleep(0.2)
        print('Digite um valor diferente de 0')
        continue

    lista.append(valor)
    parar = dsj()
    if parar == True:
        maior(lista)
        break
    