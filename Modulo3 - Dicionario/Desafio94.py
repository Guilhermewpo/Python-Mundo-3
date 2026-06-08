dicionario = dict()
lista = list()
cont = 0
idades = 0
sair = False
while True:
    while True:
        dicionario["nome"] = str(input('Digite seu nome: '))
        if dicionario["nome"].replace(" ", '').isnumeric():
            print('digite um nome (sem numero)!')
        elif dicionario["nome"].strip() == "":
            print('Não pode ficar em branco, digite o seu nome!')
        else:
            break
    while True:
        dicionario["sexo"] = str(input('Digite seu sexo[M/F]: ')).lower()[0]
        if dicionario["sexo"] in ('m','f'):
            break
        else:
            print('Digite "M" para masculino e "F" para ferminino')
    dicionario["idade"] = int(input(f'Digite sua idade: '))
    cont += 1
    lista.append(dicionario.copy())
    while True:
        dsj = input('Deseja continuar?[S/N]: ').lower()
        if dsj in ('s','sim'):
            break
        elif dsj in ('n','não','nao'):
            sair = True
            break
        else:
            print('Digite SIM pra continuar ou NÃO pra sair.')
    if sair:
        break
print(f'A quantidade de pessoas cadastradas foram: {cont}.')
for c in range(0,cont):
    idades += lista[c]["idade"]
media = idades / cont
print(f'A média da idade das pessoas cadastradas é de: {media: .2f}')
print(f'As mulheres cadastradas foram: ', end='')
for pessoas in lista:
    if pessoas["sexo"] in ('f','F'):
        print(pessoas['nome'], end=' ')
print( '\nEssas pessoas estão acima da média de idade:')
for pessoas in lista:
    if pessoas["idade"] > media:
        print(f'Nome: {pessoas["nome"]} | Idade: {pessoas["idade"]} | Sexo: {pessoas["sexo"]}')