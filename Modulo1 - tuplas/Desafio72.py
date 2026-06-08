numeros = ('zero','um','dois','três','quatro','cinco','seis','sete','oito','nove','dez','onze','doze','treze','catorze','quinze','dezesseis','dezesete','dezoito','dezenove','vinte')


while True: 
    index = int(input('Digite um número: '))

    if index < 20:
        print(f'O numero q vc digitou por extenso é: {numeros[index]}')
    else:
        print('tente novamente!')
    
    continuar = input('Deseja continuar? [S/N]: ').lower
    
    if continuar in ('n','não','nao'):
        break

