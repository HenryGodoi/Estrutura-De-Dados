
class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo =  None
        self.anterior = None

def menu():
    print('1 - Inserir dado')
    print('2 - listar dados')
    print('3 - Buscar dado')
    print('4 - Remover dado')
    print('5 - Sair')
    opc = int(input('Digite a opção:'))
    return opc

def inserir(lista, dado):
    novo = No(dado)

    if lista == None:
        lista = novo
        return lista

    novo.proximo = lista
    lista.anterior = novo
    lista = novo
    return lista

def listar(lista):
    aux = lista

    while aux != None:
        #if aux == lista:
        #    print('Anterior: ', None)
        #else:
        #    print('Anterior: ', aux.anterior.dado)
        print('Dado: ', aux.dado)
        #if aux.proximo == None:
        #    print('Proximo: None')
        #else:
        #    print('Proximo: ',aux.proximo.dado)
        aux = aux.proximo

def remover(lista, dado):
    aux = lista

    if lista == None:
        print('Lista vazia')
        return

    while aux != None:
        if aux.dado == dado: # Encontramos o dado na lista
            if aux.proximo == aux.anterior == None: # Unico elemento da Lista
                lista = None
                return lista
            elif aux == lista: # Cabeça da Lista
                lista = lista.proximo
                lista.anterior = None
                return lista
            elif aux.proximo == None: # Último elemento da lista
                aux.anterior.proximo = None
                return lista

            # Elemento no meio da lista
            aux.proximo.anterior = aux.anterior
            aux.anterior.proximo = aux.proximo
            return lista
                
        aux = aux.proximo

def main():
    lista = None
    opc = 0

    while (opc != 5):
        opc = menu()

        if opc == 1:
            dado = int(input('Dado para inserir: '))
            lista = inserir(lista, dado)
        elif opc == 2:
            lista = listar(lista)
        elif opc == 4:
            dado = int(input('Dado para remover: '))
            lista = remover(lista, dado)

main() 
