
class No:
    def __init__(self, nome):
        self.nome = nome
        self.proximo = None
        self.anterior = None

def adicionar_inicio(lista, nome):
    novo = No(nome)

    if lista is None:
        lista = novo
        return lista

    novo.proximo = lista
    lista.anterior = novo
    lista = novo
    return lista

def percorrer_frente(lista):
    aux = lista
    contador = 1

    while aux != None:
        print(f'{contador}° - {aux.nome}')
        contador += 1

        aux = aux.proximo

def percorrer_tras(lista):
    aux = lista
    contador = 1

    while aux.proximo != None:
        contador += 1

        aux = aux.proximo

    while aux != None:
        print(f'{contador}° - {aux.nome}')
        contador -= 1

        aux = aux.anterior

def menu():
    print('1 - Adicionar')
    print('2 - Percorrer pelo Primeiro')
    print('3 - Percorrer pelo Último')
    print('4 - Sair')
    opc = int(input('Digite a Opção: '))
    return opc

def main():
    lista = None
    opc = 0

    while opc != 4:
        opc = menu()

        if opc == 1:
            nome = input('Digite o nome do jogador: ')
            lista = adicionar_inicio(lista, nome)
        elif opc == 2:
            percorrer_frente(lista)
        elif opc == 3:
            percorrer_tras(lista)
        elif opc == 4:
            print('Saindo..')

main()
