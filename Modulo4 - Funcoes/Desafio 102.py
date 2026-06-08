def fatorial (num,show=False):
    """
    param:asdasd
    parado:adsasd
    parindo:adfaf
    """
    f = 1
    lista = []
    if show == True:
        for c in range(num,0,-1):
                f*=c
                lista.append(str(c))
        return " x ".join(lista) + f' = {f}'
    
    if show == False:
        for c in range(num,0,-1):
            f*=c
        return f

print(fatorial(5,show=True))
    
    