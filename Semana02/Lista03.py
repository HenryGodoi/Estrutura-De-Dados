
class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None

def menu():
    print()
    print('-----------------')
    print('1 - Inserir item')
    print('2 - Listar itens')
    print('3 - Retirar item')
    print('4 - Maiores')
    print('5 - Ultimo item')
    print('6 - Sair')
    print('-----------------')
    print()
    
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

def maiores(lista, dado):
    aux = lista
    
    if lista == None:
        print('Lista vazia')
        return
    
    while aux != None:
        if aux.dado > dado:
            print(f'{aux.dado} é maior que {dado}')
        aux = aux.proximo         

    return

def ultimo(lista):
    aux = lista
    
    if lista == None:
        print('Lista vazia')
        return
    
    while aux.proximo != None:
        aux = aux.proximo
    
    return aux

def main():
    lista = None
    opc = 0

    while opc != 6:
        opc = menu()
        if opc == 1:
            dado = int(input("Digite um dado: "))
            lista = inserir(lista, dado)
        elif opc == 2:
            listar(lista)
        elif opc == 3:
            dado = int(input('Dado para retirar: '))
            lista = retirar(lista, dado)
        elif opc == 4:
            dado = int(input('Dado maior que: '))
            lista = maiores(lista, dado)
        elif opc == 5:
            ultimo_no = ultimo(lista)
            if ultimo_no != None:
                print(f'Esse é o último número do nó: {ultimo_no.dado}')
        elif opc == 6:
            print('Saindo...')
        else:
            print('Erro! opção não encontrada.')

main()
