
class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None
        self.anterior = None

def adicionar_inicio(lista, dado):
    novo = No(dado)

    if lista is None:
        novo.proximo = novo
        novo.anterior = novo
        lista = novo
        return lista

    novo.proximo = lista
    novo.anterior = lista.anterior
    lista.anterior.proximo = novo
    lista.anterior = novo
    lista = novo
    return lista

def adicionar_final(lista, dado):
    novo = No(dado)

    if lista is None:
        novo.proximo = novo
        novo.anterior = novo
        lista = novo
        return lista

    novo.proximo = lista
    novo.anterior = lista.anterior
    lista.anterior.proximo = novo
    lista.anterior = novo
    return lista

def percorrer_frente(lista, quantidade):
    aux = lista

    if lista is None:
        print('Vazio')

    for i in range (1, quantidade + 1):
        print(f'{i}° passo - {aux.dado}')
        aux = aux.proximo

def percorrer_tras(lista, quantidade):
    aux = lista

    while aux.proximo != None:
        aux = aux.proximo

        if aux.proximo == lista:
            break

    for i in range (1, quantidade + 1):
        print(f'{i}° passo - {aux.dado}')
        aux = aux.anterior

def remover(lista, dado):
    aux = lista
    
    if lista is None:
        print('Vazio')

    while True:
        if aux == dado:
            if aux.proximo == aux:
                print('Único elemento da lista removido')
                return 
            elif aux == lista:
                lista.proximo.anterior = lista.anterior
                lista.anterior.proximo = lista.proximo
                lista = lista.proximo
                return lista
            else:
                aux.anterior.proximo = aux.proximo
                aux.proximo.anterior = aux.anterior
                return lista
                
        elif aux.proximo == lista:
            print('Dado não encontrado')
            break
        aux = aux.proximo

def menu():
    print('1 - Adicionar Inicio')
    print('2 - Adicionar Final')
    print('3 - Percorrer pelo Primeiro')
    print('4 - Percorrer pelo Último')
    print('5 - Remover')
    print('6 - Sair')
    opc = int(input('Digite a Opção: '))
    return opc

def main():
    lista = None
    opc = 0

    while opc != 6:
        opc = menu()

        if opc == 1:
            dado = input('Digite o dado: ')
            lista = adicionar_inicio(lista, dado)
        elif opc == 2:
            dado = input('Digite o dado: ')
            lista = adicionar_final(lista, dado)
        elif opc == 3:
            quantidade = int(input('Digite a quantidade para percorrer para frente: '))
            percorrer_frente(lista, quantidade)
        elif opc == 4:
            quantidade = int(input('Digite a quantidade para percorrer para trás: '))
            percorrer_tras(lista, quantidade)
        elif opc == 5:
            dado = input('Digite o dado que deseja remover: ')
            lista = remover(lista, dado)
        elif opc == 6:
            print('Saindo..')

main()
