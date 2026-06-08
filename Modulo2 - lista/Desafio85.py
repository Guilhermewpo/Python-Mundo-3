lista = list()
par = list()
impar = list()

for c in range(0,7):
    numero = int(input('Digite um valor: '))
    if numero%2 == 0:
        par.append(numero)
    else:
        impar.append(numero)
 
par.sort()
impar.sort()
lista.append(par[:])
lista.append(impar[:])


print(f'Os numeros pares são: {lista[1]}')
print(f'Os numeros impares são: {lista[0]}')
