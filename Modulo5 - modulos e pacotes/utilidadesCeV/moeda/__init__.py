def moeda(n):
    return f'R${n:.2f}'.replace('.',',')

def aumentar(p,porcentagem,m=False):
    r = porcentagem/100
    calc = p*r
    if m == False:
        return p+calc
    else:
        return moeda(p+calc)

def diminuir(p,porcentagem,m=False):
    r = porcentagem/100
    calc = p*r
    if m == False:
        return p-calc
    else:
        return moeda(p-calc)

def metade(n,m=False):
    if m == False:
        return n/2
    else:
        return moeda(n/2)

def dobro(n,m=False):
    if m == False:
        return n*2
    else:
        return moeda(n*2)

def resumo(p,a,d):
    
    print('RESUMO DO VALOR')

    print(f'{'Dobro do Preço:':<20} {dobro(p,True)}')
    print(f'{'Metade do Preço:':<20} {metade(p,True)}')
    print(f'{f'{a}% de Aumento:':<20} {aumentar(p,a,True)}')
    print(f'{f'{d}% de Redução:':<20} {diminuir(p,d, True)}')
    