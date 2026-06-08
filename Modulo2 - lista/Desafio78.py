lista = []
for c in range(0,5):
    lista.append(int(input('Digite um valor: ')))

maior = max(lista)
menor = min(lista)

print(f'Na lita {lista}\nO maior valor é: {maior} e esta no indice: {lista.index(max(lista))} da lista\nO menor valor é: {menor} esta no indice: {lista.index(min(lista))} da lista.')
