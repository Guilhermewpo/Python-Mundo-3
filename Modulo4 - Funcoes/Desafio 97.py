def linhatitulo(txt):
    tam = len(txt)
    print('~'*tam)
    print(f'{txt}')
    print('~'*tam)
while True:
    while True:
        titulo = input('Digite o seu título: ').upper()
        if titulo == '':
             print('[ERRO] Digite algum título')
        else:
             linhatitulo(titulo)
             break
    while True:

        try:
            dsj = input('Deseja encerrar o programa? [S/N]').upper().strip()[0]
        except IndexError:
             print('[ERRO], Digite sim ou não')
             continue
        if dsj in ('S','N'):
                break
        else:
            print('(ERRO), Digite Sim ou não')
    if dsj == 'S':
        break