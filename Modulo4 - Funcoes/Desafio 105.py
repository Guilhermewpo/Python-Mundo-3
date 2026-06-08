def notas(*notas, sit =False):
    """
    NOTAS: UMA OU MAIS NOTAS ACEITAS
    SIT: MOSTRAR SITUAÇÃO DA MÉDIA
    """
    lista = []
    dicionario = dict()
    for n in enumerate(notas):
        lista.append(n[1])
    
    dicionario['Total'] = len(lista)
    dicionario['Maior'] = max(lista)
    dicionario['Menor'] = min(lista)
    dicionario['Media'] = sum(lista) / len(lista)
    if sit == True:
        if dicionario['Media'] >= 7:
            dicionario['Situação'] = 'BOA'
        elif dicionario['Media'] >= 6:
            dicionario['Situação'] = 'RAZOAVEL'
        else:
            dicionario['Situação'] = 'RUIM'
    return dicionario

resp = notas(5.5,9.5,10,6.5,sit=True)
print(resp)