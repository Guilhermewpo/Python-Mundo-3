from time import sleep

def linhatitulo(txt):
    tam = len(txt)
    print('~'*tam)
    print(f'{txt}'.upper())
    print('~'*tam)

def contagem(inicio,fim,passo):

    if passo == 0:
        print('o valor "0" não funciona na função, então consideraremos passo igual a 1')
        passo = 1 
    passo = abs(passo)
    if inicio < fim:
        while inicio <= fim:
            print(inicio,end=' ',flush='True')
            sleep(0.2)
            inicio += passo
    else:
        while inicio >= fim:
            print(f'{inicio}',end=' ',flush='True')
            sleep(0.2)
            inicio -= passo


linhatitulo('Contagem de 1 até 10 de 1 em 1')
contagem(1,10,1)
print('\n')
linhatitulo('Contagem de 10 até 0 de 2 em 2')
contagem(10,0,2)
print('\n')
linhatitulo('agora é a sua vez de personalizar a contagem')
ini = int(input('INICIO: '))
final= int(input('FIM: '))
pas = int(input('PASSO: '))

msg =print(f'CONTAGEM DE {ini} ATÉ {final} DE {pas} EM {pas}')
contagem(ini,final,pas)