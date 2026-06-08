from d115.Variaveis import cores
from time import sleep

pessoas = list()
lista = list()

def dsj(msg):
    while True:
        desejo = input(f'{msg}[S/N]: ').lower()
        if desejo in ('s','n'):
            return desejo == 's'


def cadastramento():
    while True:
        lista.append(input('Digite o nome: '))
        while True:
            try:
                idade = float(input('Digite a idade: '))
            except ValueError:
                print('Digite a idade correta')
                continue
            except KeyboardInterrupt:
                print('Não deixe vazio a idade')
                continue
            else:
                lista.append(idade)
                pessoas.append(lista[:])
                lista.clear()
                r = dsj('Deseja Sair?')
                if r == True:
                    break
                else:
                    break
                
        if r == True:
            break


def linhas(n):
    print('~'*n)


def titulo(msg,n=50):
    linhas(n)
    print(f'{msg}'.center(n))
    linhas(n)


def opc(n):
    while True:
        try:
            opcao = int(input(f'{cores['amarelo']}Sua Opção: {cores['reset']}'))
        except ValueError:
            print('Digite um valor inteiro')
        except KeyboardInterrupt:
            print('Não deixe em branco.')
        else:
            if opcao > int(n):
                print(f'{cores['vermelho']}ERRO! Digite uma opção Válida!{cores['reset']}')
                continue
            else:
                return opcao


def painel():
    while True:
        sleep(0.4)
        titulo('PAINEL DE PESSOAS',70)
        print(f'{cores['amarelo']}1{cores['reset']} - {cores['azul']}Ver pessoas cadastradas{cores['reset']}\n' 
            f'{cores['amarelo']}2{cores['reset']} - {cores['azul']}Cadastrar nova Pessoa{cores['reset']}\n' \
            f'{cores['amarelo']}3{cores['reset']} - {cores['azul']}Sair do Sistema{cores['reset']}')
        linhas(70)
        r = opc(3)
        if r == 1:
            cadastradas()
            sleep(0.7)
        elif r == 2:
            sleep(0.7)
            cadastrar_n()
        else:
            sleep(0.7)
            titulo('Saindo do sistema... Ate logo!',70)
            sleep(0.5)
            break

def cadastradas():
    titulo('Pessoas Cadastradas',70)
    with open('pessoas_Cadastradas.txt','r', encoding='utf-8') as file:
        print(file.read())
def cadastrar_n():
        titulo('Cadastrar',70)
        while True: 
            nome = input('Nome: ')

            tem_invalido = False
            for letra in nome:
                if not (letra.isalpha() or letra == ' '):
                    tem_invalido = True
                    break
            if nome == '':
                tem_invalido = True

            if tem_invalido:
                print('Digite apenas letras no nome!')
                continue

            while True:
                try:
                    sleep(0.5)
                    idade = int(input('Idade: '))
                except ValueError:
                    sleep(0.3)
                    print('Digite a idade correta!')
                except KeyboardInterrupt:
                    sleep(0.3)
                    print('Não deixe o espaço em branco')
                else:
                    if idade > 105:
                        sleep(0.3)
                        print('Esta idade esta acima do normal!')
                        sleep(0.5)
                        r = dsj('Esta é a idade correta?')
                        if r == True:
                            idade = idade
                            print(f'Registro de {nome} adicionado!')
                            break
                        else:
                            sleep(0.3)
                            print('Digite a idade correta!')
                            continue
                    else:
                        print(f'Registro de {nome} adicionado!')
                        break
            with open('pessoas_Cadastradas.txt', 'a', encoding='utf-8') as file:
                file.write(f'{nome:<50}{idade:>5} anos\n')
            break

def create_file():
    try:
        with open('pessoas_Cadastradas.txt', 'x', encoding='utf-8') as file:
            print('Arquivo Criado com sucesso!')
    except FileExistsError:
        print('Arquivo ja criado!')
    

