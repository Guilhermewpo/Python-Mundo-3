pessoas = {'nome': 'Guilherme', 'sexo': 'M', 'idade': 24}
pessoas['peso'] = 98.5


print(f'O {pessoas["nome"]} tem {pessoas["idade"]} anos.')
print(pessoas.keys())
print(pessoas.values())
print(pessoas.items())


for k, v in pessoas.items():
    print(f'{k} = {v}')


brasil = []
estado1 = {'uf': 'Rio de Janeiro', 'sigla': 'RJ'}
estado2 = {'uf': 'São Paulo', 'sigla': 'SP'}
brasil.append(estado1)
brasil.append(estado2)

print(brasil[0]['sigla'])