def area(largura,comprimento):
    calc_area= largura*comprimento
    print(f'a área do terreno L: {largura} x C: {comprimento} é igual a: {calc_area}m²')

a = float(input('LARGURA (m): '))
b = float(input('COMPRIMENTO (m): '))
area(a,b)