estado = dict()
brasil = list()

for c in range(0,3):
    estado['uf'] = str(input('Digite a UF do estado: '))
    estado['Sigla'] = str(input('Digite a sigla do estado: '))
    brasil.append(estado.copy())


for total in brasil:
    for v in total.values():
        print(f'{v}')