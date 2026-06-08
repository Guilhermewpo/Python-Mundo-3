def contador(*num):
    for v in num:
        print(f'{v} ', end='')
    print('\nFIM!')
def contador1(*num):
    tam = len(num)
    print(f'Recebi os valores {num} que possuem {tam} números')

contador1(2,3,4)
contador1(4,2)
contador1(2,3,4,8,6,5)