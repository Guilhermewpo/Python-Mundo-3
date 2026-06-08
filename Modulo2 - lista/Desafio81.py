lista = []
while True:
    try:
        lista.append(int(input('Digite um número: ')))
    except ValueError:
        print('Digite um numero inteiro!')
        continue
    while True:
        cnt = input('Deseja continuar?[S/N]: ')
        if cnt in ('s','sim'):
            break
        elif cnt in ('n','não','nao'):
            fechar = True
            break
        else:
            print('Digite'' S ''para continuar ou '' N ''para sair ')
    if 'fechar' in locals() and fechar:
        break

lista.sort(reverse=True)

print(f'Foram digitados {len(lista)} numeros.\nA lista ordenada em ordem decrescente: {lista}')
print(f'O numero 5 esta dentro da lista' if 5 in lista else 'O numero 5 não esta dentro da lista')