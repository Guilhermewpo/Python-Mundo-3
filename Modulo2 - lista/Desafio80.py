lista = []

for c in range(0,5):
    numero = int(input('Digite um número: '))
    if len(lista) == 0 or numero > lista[-1]:
        lista.append(numero)
        print(f'O numero {numero} foi adicionado no ultimo bloco da lista')
    else:
        for pos,n in enumerate(lista):
            if numero <= n:
                lista.insert(pos,numero)
                print(f'o numero {numero} foi colocado na posição {pos}')
                break
print(lista)