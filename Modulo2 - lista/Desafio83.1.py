lista = []

expressao = input('Digite uma expressão matematica: ')

for c in range(0, len(expressao)):
    lista.append(expressao[c])
if lista.count('(') == lista.count(')'):
    print('Sua expressão esta válida!')