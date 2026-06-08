dicionario = dict()

dicionario['nome'] = str(input('Digite o nome do aluno: '))
dicionario['media'] = float(input(f'Digite a média de {dicionario["nome"]}: '))

if dicionario["media"] <= 5:
    dicionario["situação"] = 'Reprovado'
elif dicionario["media"] < 7:
    dicionario["situação"] = 'Recuperação'
else:
    dicionario["situação"] = 'Aprovado'

for k, v in dicionario.items():
    print(f'O {k} é igual a {v}')