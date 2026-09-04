class No:
    def __init__(self, id):
        self.id = id
        self.bastao = True
        self.proximo = None
        self.anterior = None

def adicionar(lista, id):
    no = No(id)

    if lista == None:
        no.proximo = no
        no.anterior = no
        lista = no
        return lista 

    no.proximo = lista
    no.anterior = lista.anterior
    lista.anterior.proximo = no
    lista.anterior = no
    lista.bastao = False
    lista = no
    return lista

def remover(lista, id):
    aux = lista

    if lista == None:
        print('Lista Vazia')
        return

    while True:
        if aux.id == id:
            if aux.proximo == aux:
                print('Único elemento da lista removido')
                return None
            elif aux == lista:
                lista.proximo.anterior = lista.anterior
                lista.anterior.proximo = lista.proximo
                lista = lista.proximo
                return lista
            else: 
                aux.proximo.anterior = aux.anterior
                aux.anterior.proximo = aux.proximo
                return lista
            
        elif aux.proximo == lista:
            print('Dado não encontrado')
            return lista
        aux = aux.proximo

def simulacao(lista):
    aux = lista

    if lista == None:
        print('Lista Vazia')
        return

    while True:
        print(f'- {aux.id}, está com o bastão ({aux.bastao})')
        aux.bastao = False
        if aux.proximo == lista:
            return lista
        print(f'- {aux.id}, passou o bastão ({aux.bastao})')
        aux.proximo.bastao = True
           
        aux = aux.proximo

def menu():
    print('1 - Adicionar')
    print('2 - Remover')
    print('3 - Simulação')
    print('4 - Sair')
    opc = int(input('Digite a opção: '))
    return opc

def main():
    lista = None
    opc = 0

    while opc != 4:
        opc = menu()

        if opc == 1:
            id = int(input("Digite o id do atleta: "))
            lista = adicionar(lista, id)
        elif opc == 2:
            id = int(input("Digite o id que será removido: "))
            lista = remover(lista, id)
        elif opc == 3:
            lista = simulacao(lista)
        elif opc == 4:
            print('Saindo..')

main()
