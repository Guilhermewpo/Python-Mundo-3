def faturial (num=1):
    f = 1
    for c in range(num, 0, -1):
        f*= c
    return f


n = int(input('Digite o numero faturial: '))

f1= faturial(4)
f2=faturial(3)
f3=faturial()


print(f'O faturial de {n} é igual á: {faturial(n)}')
print(f'Os resultados são: {f1}, {f2} e {f3}')