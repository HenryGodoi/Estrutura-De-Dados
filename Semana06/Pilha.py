
class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None

def inserir(pilha, dado):
    no = No(dado)

    if pilha == None:
        pilha = no
        return pilha

    no.proximo = pilha
    pilha = no
    return pilha

def listar(pilha):
    aux = pilha
    contador = 1

    if pilha == None:
        print('Pilha vazia')
        return
    while aux != None:
        print(f'{contador} = {aux.dado}')
        aux = aux.proximo
        contador += 1

def remover(pilha):

    if pilha == None:
        print('Pilha vazia')

    return pilha.proximo

def menu():
    print('1 - Inserir na pilha')
    print('2 - Listar pilha')
    print('3 - Remover da pilha')
    print('4 - Sair')
    opc = int(input('Digite a opção: '))
    return opc

def main():
    opc = 0
    Pilha = None

    while opc != 4:
        opc= menu()
        if opc == 1:
            dado = int(input('Digite um valor: '))
            Pilha = inserir(Pilha, dado)
        elif opc == 2:
            listar(Pilha)
        elif opc == 3:
            Pilha = remover(Pilha)
        elif opc == 4:
            print('Saindo..')
        else:
            print('Opção inválida, tente novamente.')

main()
