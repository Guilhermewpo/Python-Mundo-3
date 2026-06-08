lista = []
matriz0= []
lista.append(matriz0)
matriz1= []
lista.append(matriz1)
matriz2= []
lista.append(matriz2)
soma_todos = 0
soma_terceira_coluna = 0
for n in range(0,3):
    for p in range(0,3):
        numero = int(input(f'Digite um valor para [{n}][{p}]: '))
        if n == 0:
            matriz0.append(numero)
        elif n == 1:
            matriz1.append(numero)

        elif n == 2:
            matriz2.append(numero)
        
        if p == 2:
            soma_terceira_coluna += numero
            
        if numero%2 == 0:
         soma_todos += numero

            
    

for i in range(0,3):
        print(f' [{lista[i][0]}] [{lista[i][1]}] [{lista[i][2]}]')

print(f'A soma de todos os numeros pares é: {soma_todos}\nA soma dos numeros da terceira coluna é: {soma_terceira_coluna}\nO maior numero da segunda fileira é: {max(matriz1)}')