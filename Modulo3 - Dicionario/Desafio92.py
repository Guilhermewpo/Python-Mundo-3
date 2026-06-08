from datetime import datetime
dicionario = dict()
ano_atual = datetime.now().year

dicionario["nome"] =str(input('Digite seu nome: '))
dicionario["Idade"] = ano_atual-int(input('Digite seu ano de nascimento: '))
dicionario["carteira de trabalho"] = int(input('Digite sua carteira de trabalho (0 não tem): '))

if dicionario["carteira de trabalho"] != 0:
    dicionario["Ano de contratação"] = int(input('Ano de contratação: '))
    dicionario["Salário"] = float(input('Digite o salário: '))
    aposentadoria = (35-(ano_atual-dicionario["Ano de contratação"]))+ dicionario["Idade"]
    dicionario["aposentadoria"] = aposentadoria
    
for k,v in dicionario.items():
    print(f'{k} tem o valor {v}')


