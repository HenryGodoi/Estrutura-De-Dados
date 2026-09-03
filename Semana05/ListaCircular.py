
class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None
        self.anterior = None

def inserir(lista, dado):
    no = No(dado)

    if lista == None:
        no.proximo = no
        no.anterior = no
        lista = no
        return lista

    no.proximo = lista
    no.anterior = lista.anterior
    lista.anterior.proximo = no
    lista.anterior = no
    lista = no
    return lista

def listar(lista):
    aux = lista

    if lista == None:
        print('Lista Vazia')

    while True:
        print(f'- {aux.dado}')

        if aux.proximo == lista:
            return
        aux = aux.proximo

def excluir(lista, dado):
    aux = lista

    if lista == None:
        print('Lista Vazia')

    while True:
        if aux.dado == dado:
            if aux.proximo == aux:
                print('Único elemento da lista removido')
                return None
            elif aux == lista: # Cabeça da lista
                lista.proximo.anterior = lista.anterior
                lista.anterior.proximo = lista.proximo
                lista = lista.proximo
                return lista
            else: # Meio da lista e final da lista
                aux.proximo.anterior = aux.anterior
                aux.anterior.proximo = aux.proximo
                return lista
            
        elif aux.proximo == lista:
            print('Dado não encontrado')
            return lista
        aux = aux.proximo

def menu():
    print('1 - Inserir')
    print('2 - Listar')
    print('3 - Excluir')
    print('4 - Sair')
    opc = int(input('Digite a opção: '))
    return opc

def main():
    lista = None
    opc = 0

    while opc != 4:
        opc = menu()
        if opc == 1:
            dado = int(input('Digite o dado: '))
            lista = inserir(lista, dado)
        elif opc == 2:
            lista = listar(lista)
        elif opc == 3:
            dado = int(input('Digite o dado para remover: '))
            lista = excluir(lista, dado)

main()
