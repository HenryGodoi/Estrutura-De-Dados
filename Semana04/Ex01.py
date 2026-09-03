class No:
    def __init__(self, matricula, nome, nota):
        self.matricula = matricula
        self.nome = nome
        self.situacao = True
        self.nota = nota
        self.proximo = None

def menu():
    print('1 - cadastrar um aluno no final da lista')
    print('2 - listar todos os alunos cadastrados')
    print('3 - listar apenas alunos ativos no sistema')
    print('4 - listar apenas alunos desativados no sistema')
    print('5 - buscar um aluno pela matrícula')
    print('6 - alterar nota final de um aluno')
    print('7 - alterar a situação do aluno')
    print('8 - remover um aluno da lista')
    print('9 - informar a quantidade de alunos cadastrados')
    print('10 - calcular a média das notas da turma')
    print('11 - calcular a média das notas dos alunos ativos no sistema')
    print('12 - Sair')
    opc = int(input('Digite a sua opção: '))
    return opc

def cadastrar(turma, matricula, nome, nota):
    novo = No(matricula, nome, nota)

    if turma == None:
        turma = novo
        return novo

    turma.proximo = novo
    turma = novo
    return turma

def listar(turma):
    aux = turma

    while aux != None:
        print()
        print(f'- Matricula: {aux.matricula}')
        print(f'- Nome: {aux.nome}')
        print(f'- Situação: {aux.situacao}')
        print(f'- Nota: {aux.nota}')

        aux = aux.proximo

def listar_on(turma):
    aux = turma

    while aux != None:
        if aux.situacao == True:
            print()
            print(f'- Matricula: {aux.matricula}')
            print(f'- Nome: {aux.nome}')
            print(f'- Situação: {aux.situacao}')
            print(f'- Nota: {aux.nota}')
            
        aux = aux.proximo

def listar_off(turma):
    aux = turma

    while aux != None:
        if aux.situacao == False:
            print()
            print(f'- Matricula: {aux.matricula}')
            print(f'- Nome: {aux.nome}')
            print(f'- Situação: {aux.situacao}')
            print(f'- Nota: {aux.nota}')
            
        aux = aux.proximo

def buscar(turma, matricula):
    aux = turma

    while aux == None:
        if aux.matricula == matricula:
            print()
            print(f'- Matricula: {aux.matricula}')
            print(f'- Nome: {aux.nome}')
            print(f'- Situação: {aux.situacao}')
            print(f'- Nota: {aux.nota}')

        aux = aux.proximo

def alterar_nota(turma, matricula, nota):
    aux = turma

    while aux == None:
        if aux.matricula == matricula:
            print()
            print(f'- Matricula: {aux.matricula}')
            print(f'- Nome: {aux.nome}')
            print(f'- Situação: {aux.situacao}')
            print(f'- Nota Antiga: {aux.nota}')
            print(f'- Nota Nova: {nota}')
            aux.nota = nota
            return turma
        
        aux = aux.proximo

def alterar_situacao(turma, matricula):
    aux = turma

    while aux == None:
        if aux.matricula == matricula:
            aux.situacao = False
            print()
            print(f'- Matricula: {aux.matricula}')
            print(f'- Nome: {aux.nome}')
            print(f'- Situação Atual: {aux.situacao}')
            return turma
        
        aux = aux.proximo

def remover(turma, matricula):
    aux = turma
    anterior = None

    while aux == None:
        if aux.matricula == matricula:
            if aux == turma:
                turma = turma.proximo
                return turma
            else:
                anterior.proximo = aux.proximo
                return turma
        anterior = aux
        aux = aux.proximo

    print('Dado não encontrado')
    return turma

def quantidade(turma):
    aux = turma
    contador = 0

    while aux == None:
        contador += 1

        aux = aux.proximo

    print(f'No total são {contador} alunos cadastrados')

def media(turma):
    aux = turma
    contador = 0
    sm_nota = 0
    media = 0

    while aux == None:
        contador += 1
        sm_nota += aux.nota

        aux = aux.proximo

    media = sm_nota/contador
    print (f'A média das notas da turma é: {media}')

def media_ativos(turma):
    aux = turma
    contador = 0
    sm_nota = 0
    media = 0

    while aux == None:
        if aux.situacao == True:
            contador += 1
            sm_nota += aux.nota

        aux = aux.proximo

    media = sm_nota/contador
    print (f'A média das notas dos ativos é: {media}')

def main():
    turma = None
    opc = 0

    while opc != 12:
        opc = menu()

        if opc == 1:
            matricula = int(input('Digite a matricula do aluno'))
            nome = int(input('Digite o nome do aluno'))
            nota = int(input('Digite a nota final do aluno'))
            turma = cadastrar(turma, matricula, nome, nota)
        elif opc == 2:
            listar(turma)
        elif opc == 3:
            listar_on(turma)
        elif opc == 4:
            listar_off(turma)
        elif opc == 5:
            matricula = int(input('Digite a matricula do aluno'))
            turma = buscar(turma, matricula)
        elif opc == 6:
            matricula = int(input('Digite a matricula do aluno'))
            nota = int(input('Digite a nova nota final do aluno'))
            turma = alterar_nota(turma, matricula, nota)
        elif opc == 7:
            matricula = int(input('Digite a matricula do aluno'))
            turma = alterar_situacao(turma, matricula)
        elif opc == 8:
            matricula = int(input('Digite a matricula do aluno'))
            turma = remover(turma, matricula)
        elif opc == 9:
            quantidade(turma)
        elif opc == 10:
            media(turma)
        elif opc == 11:
            media_ativos(turma)
        elif opc == 12:
            print('Saindo..')

main()
