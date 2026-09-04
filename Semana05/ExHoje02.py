
class No:
    def __init__(self, parada):
        self.parada = parada
        self.proximo = None
        self.anterior = None

def menu():
    print('1 - Adicionar Nova Parada')
    print('2 - Remover Parada')
    print('3 - Simular')
    print('4 - Sair')
    opc = int(input("Digite a Opção: "))
    return opc

def adicionar(lista, parada):
    no = No(parada)

    if lista is None:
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

def remover(lista, parada):
    aux = lista

    if lista is None:
        print('Nenhuma Parada')
        return

    while True:
        if aux.parada == parada:
            if aux.proximo == lista:
                print('Única parada removida')
                return 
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
            print('Parada não encontrada')
            return lista
        aux = aux.proximo

def simular(lista):
    aux = lista

    if lista == None:
        print('Nenhuma Parada')

    while True:
        print(f'Parada Atual: {aux.parada}, Próxima Parada: {aux.proximo.parada}.')

        if aux.proximo == lista:
            return
        aux = aux.proximo

def main():
    lista = None
    opc = 0

    while opc != 4:
        opc = menu()

        if opc == 1:
            parada = input('Digite o nome da parada: ')
            lista = adicionar(lista, parada)
        elif opc == 2:
            parada = input('Digite o nome da parada para ser removido: ')
            lista = remover(lista, parada)
        elif opc == 3:
            lista = simular(lista)
        elif opc == 4:
            print('Saindo..')

main()
