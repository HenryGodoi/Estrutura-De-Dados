
class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


def menu():
    print('1 - Inserir item')
    print('2 - Listar itens')
    print('3 - Buscar item')
    print('4 - Retirar item')
    print('5 - Sair')
    opcao = int(input('Digite a opção: '))
    return opcao


def inserir(lista, dado):
    no = No(dado)

    if lista == None:
        lista = no
        return lista

    no.proximo = lista
    lista = no
    return lista


def listar(lista):
    aux = lista

    while aux != None:
        print(' - ', aux.dado)
        aux = aux.proximo


def buscar(lista, dado):
    aux = lista

    while aux != None:
        if aux.dado == dado:
            print(dado, 'foi encontrado na lista')
            return
        aux = aux.proximo

    print(dado, 'não foi encontrado na lista.')


def retirar(lista, dado):
    aux = lista
    anterior = None

    if lista == None:
        print('Lista vazia')
        return

    while aux != None:
        if aux.dado == dado:
            if aux == lista: # primeiro elemento da lista
                lista = lista.proximo
                return lista
            else:
                anterior.proximo = aux.proximo
                return lista
        anterior = aux
        aux = aux.proximo

    print('Dado não encontrado')
    return lista


def main():
    lista = None
    opc = 0

    while opc != 5:
        opc = menu()
        if opc == 1:
            dado = int(input("Digite um dado: "))
            lista = inserir(lista, dado)
        elif opc == 2:
            listar(lista)
        elif opc == 3:
            dado = int(input('Dado para buscar: '))
            buscar(lista, dado)
        elif opc == 4:
            dado = int(input('Dado para retirar: '))
            lista = retirar(lista, dado)
        elif opc == 5:
            print('Saindo...')
        else:
            print('Erro! opção não encontrada.')

main()
