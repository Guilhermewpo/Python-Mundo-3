from time import sleep

def manual():
    acessando = 'Acessando o manual do '
    while True:
        manuais =input('\033[36m<Função ou Biblioteca> \033[0m')
        if manuais.lower() == 'fim':
            sleep(0.5)
            print(f'\033[31mATÉ LOGO!\033[0m')
            break
        sleep(0.5)
        print('\033[32m~\033[0m' * (len(manuais)+len(acessando)))
        print(f'\033[32m{acessando}{manuais}\033[0m')
        print('\033[32m~\033[0m' * (len(manuais)+len(acessando)))
        sleep(0.5)
        help(manuais)


manual()