def leiaint():
    while True:
        try:
            n= int(input('Digite um número inteiro: ').replace(',','.'))
        except ValueError:
            print('\033[31mERRO! Digite um numero inteiro válido.\033[0m')
        else:
            return int(n)

def leiareal():
    while True:
        try:
            r=float(input('Digite um numero real: ').replace(',','.'))
        except (ValueError,TypeError):
            print('\033[31mERRO! Digite um numero Real válido.\033[0m')
        except KeyboardInterrupt:
            print('\033[31mERRO! Você não digitou nenhum valor.\033[0m')
        else:
            return r

print(f'\033[32mO valor inteiro foi: {leiaint()} e o valor real foi: {leiareal()}\033[0m') 