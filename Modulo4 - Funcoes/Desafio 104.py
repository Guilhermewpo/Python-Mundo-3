def leiaint():
    while True:
        try:
            n= float(input('Digite um número: '))
        except ValueError:
            print('\033[31mERRO! Digite um numero inteiro válido.\033[0m')
        continue
        return n

print(f'\033[32mO valor que você digitou foi {leiaint()}\033[0m') 