'''
Faça um algoritmo que utilize lista duplamente encadeada para armazenar informações de alunos. Cada nó deve conter:
Identificador (ID)
Nome do aluno
Nota final
O algoritmo deve apresentar o seguinte menu principal:
Inserir aluno
Listar alunos
Remover aluno
Mostrar situação dos alunos
Listar todos os alunos classificados como:
Aprovado (nota ≥ 7,0)
Exame (nota entre 4,0 e 6,9)
Reprovado (nota < 4,0)
Sair
'''

class No():
    def __init__(self, id, nome, nota):
        self.id = id
        self.nome = nome
        self.nota = nota
        self.proximo = None
        self.anterior = None

def menu():
    print('1 - Inserir aluno')
    print('2 - Listar alunos')
    print('3 - Remover aluno')
    print('4 - Mostrar situação dos alunos')
    print('5 - Classificar os alunos.')
    print('6 - Sair')
    opc = int(input("Digite a opção: "))
    return opc

def inserir(aluno, id, nome, nota):
    novo = No(id, nome, nota)

    if aluno == None:
        aluno = novo
        return aluno
    
    novo.proximo = aluno
    aluno.anterior = novo
    aluno = novo
    return aluno

def listar(aluno):
    aux = aluno

    while aux != None:
        print()
        print(f'- Nome: {aux.nome}, ID: {aux.id}')

        aux = aux.proximo

def remover(aluno, id):
    aux = aluno

    if aluno == None:
        print('Lista Vazia')

    while aux != None:
        if aux.id == id:
            if aux.proximo == aux.anterior == None: 
                id = None
                return aluno
            elif aux == aluno: 
                aluno = aluno.proximo
                aluno.anterior = None
                return aluno
            elif aux.proximo == None: 
                aux.anterior.proximo = None
                return aluno

            aux.proximo.anterior = aux.anterior
            aux.anterior.proximo = aux.proximo
            return aluno
                
        aux = aux.proximo

def mostrar(aluno, id):
    aux = aluno

    while aux != None:
        if aux.id == id:
            print('--------------------')
            print('- ID:', aux.id)
            print('- Nome:', aux.nome)
            print('- Nota Final:', aux.nota)
            print('--------------------')
            return
        
        aux = aux.proximo

def situacao(aluno):
    aux = aluno

    while aux != None:
        if aux.nota >= 7:
            print(f'Aluno {aux.nome} - Aprovado.')
        elif aux.nota >= 4 and aux.nota <= 6.9:
            print(f'Aluno {aux.nome} - Exame.')
        else:
            print(f'Aluno {aux.nome} - Reprovado.')

        aux = aux.proximo

def main():
    aluno = None
    opc = 0

    while (opc != 6):
        opc = menu()

        if opc == 1:
            id = int(input('Inserir identificador(ID): '))
            nome = (input('Inserir Nome: '))
            nota = int(input('Inserir Nota final: '))
            aluno = inserir(aluno, id, nome, nota)
        elif opc == 2:
            listar(aluno)
        elif opc == 3:
            id = int(input('Digite o ID do aluno que será removido: '))
            aluno = remover(aluno, id)
        elif opc == 4:
            id = int(input('Digite o ID do aluno: '))
            mostrar(aluno, id)
        elif opc == 5:
            situacao(aluno)
        elif opc == 6:
            print('Saindo...')

main()
