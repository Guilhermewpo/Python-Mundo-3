completa = []
pares = []
impares = []

while True:
    try:
        numero = int(input('Digite um número: '))

    except ValueError:
        print('Digite um valor inteiro!')
        continue
    completa.append(numero)

    if numero%2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

    while True:
        continuar = input('Quer continuar?[S/N]: ').lower()

        if continuar in ('s','sim'):
            break
        elif continuar in ('n','não','nao'):
            sair = True
            break
        else:
            print('Digite um valor válido!')
    
    if 'sair' in locals() and sair:
        break

print(f'A lista completa: {completa}\nA lista com os números pares: {pares}\nA lista com os números impares: {impares}')
