tupla = []
pares = []

for c in range(0,4):
    numeros = int(input('Digite um numero: '))
    tupla.append(numeros)
    if numeros%2 == 0:
        pares.append(numeros)
tupla = tuple(tupla)
pares = tuple(pares)
pares_formatado = ','.join(str(p) for p in pares)
print(tupla)

if tupla.count(3) == 0:
    print(f'Apareceu o valor 9: {tupla.count(9)} vezes\nNão existe o numero 3 na tupla\nOs numeros pares são: {pares_formatado} ')
else:  
    print(f'Apareceu o valor 9: {tupla.count(9)} vezes\nO primeiro valor 3 foi digitado na posição: {tupla.index(3)+1}\nOs numeros pares são: {pares_formatado} ')