lista = []
alunosenota = []
lista.append(alunosenota)
cont = 0
while True:
    nome = str(input('Digite o nome do aluno: '))
    try:
        nota1= float(input('Digite a primeira nota: '))
    except ValueError:
        print('Digite o valor correto!')
        continue
    try:
        nota2= float(input('Digite a segunda nota: '))
    except ValueError:
        print('Digite o valor correto!')
        continue
    cont +=1
    alunosenota.append([nome,nota1,nota2])

    while True:
        continuar = input('Deseja continuar? [S/N]: ').lower()

        if continuar in ('s','sim'):
            break
        if continuar in ('n','não','nao'):
            sair = True
            break
        else:
            print('Digite SIM para continuar e NÂO para sair.')

    if 'sair' in locals() and sair:
        break

for c in range(0,cont):
    print (f'A média do aluno: {lista[0][c][0]} a média é: {(lista[0][c][1]+lista[0][c][2])/2}')


dsj = input('Você deseja ver a nota de cada um do alunos individualmente?[S/N]: ').lower()

if dsj in ('s','sim'):
    for c in range(0,cont):
        print(f'O aluno {lista[0][c][0]} primeira nota foi: {lista[0][c][1]} e a segunda nota foi: {lista[0][c][2]}')
elif dsj in ('n','não','nao'):
    exit
else:
    print('Digite SIM para saber a nota individual de cada aluno ou NÃO para não ver.')