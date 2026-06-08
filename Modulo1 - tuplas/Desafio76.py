produtos_preco = []

while True:

    produto = input('Digite o nome do produto: ')
    preco = int(input('Digite o preço do produto: '))

    produtos_preco.append((produto, preco))
    
    continuar = input('Você deseja continuar?[S/N]: ')

    if continuar in ('n', 'não', 'nao'):
        break
        
produtos_preco = tuple(produtos_preco)
print('    PRODUTO    ||    PREÇO    ')
for pos,c in enumerate(produtos_preco):

    print(f'     {produtos_preco[pos][0]}     ||      {produtos_preco[pos][1]}       ')