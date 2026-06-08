def voto(ano):
    from datetime import datetime
    ano_atual = datetime.now().year
    idade = ano_atual - ano

    if idade >= 65:
        return f'com {idade} anos, o voto é: Opcional'
    elif idade >= 18:
        return f'com {idade} anos, o voto é: Obrigatorio'
    elif idade < 18:
        return f'com {idade} anos, o voto é: Não obrigatorio'
    
    

ano_1 = int(input('Digite o ano: '))


print(f'{voto(ano_1)}')
   