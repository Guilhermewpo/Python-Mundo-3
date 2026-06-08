def leiadinheiro():
    tentativa = False
    valor = 0
    while True:
        d = str(input('Digite o preço: R$').replace(',','.').strip())
        if d.isnumeric() == True:
            valor = float(d)
            tentativa = True
        elif d.replace('.','', 1).isdigit():
            valor = float(d)
            tentativa = True
        else:
            print(f'[ERRO]: "{d}" é um valor inválido!')
            
        if tentativa:
            break
    return valor
        