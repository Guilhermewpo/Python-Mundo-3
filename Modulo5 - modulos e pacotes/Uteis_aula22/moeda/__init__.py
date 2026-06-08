
def moeda(n):
    return 'R$'+str(n)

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

    print(f'Dobro do Preço:      {dobro(p,True)}')
    print(f'Metade do Preço:     {metade(p,True)}')
    print(f'{a} de Aumento:      {aumentar(p,a,True)}')
    print(f'{d} de Redução:      {diminuir(p,d, True)}')
    