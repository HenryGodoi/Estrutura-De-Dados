
class No:
    def __init__(self, nome, gol):
        self.nome = nome
        self.gol = gol
        self.proximo = None

def adicionar_inicio(lista, nome, gol):
    novo = No(nome, gol)

    if lista is None:
        lista = novo
        return lista

    novo.proximo = lista
    lista = novo
    return lista

def percorrer(lista):
    aux = lista
    contador = 1

    while aux != None:
        print(f'{contador}° - {aux.nome}')

        contador += 1
        aux = aux.proximo

def adicionar_final(lista, nome, gol):
    novo = No(nome, gol)
    aux = lista

    if lista is None:
        lista = novo
        return lista

    while aux != None:
        if aux.proximo == None:
            aux.proximo = novo
            return lista

        aux = aux.proximo

def media_gol(lista):
    aux = lista
    contador = 0
    soma = 0

    while aux != None:
        soma += aux.gol
        contador += 1
        aux = aux.proximo

    print(f'a média de gols dos jogadores é: {soma/contador} gols')

def menu():
    print('1 - adicionar no inicio')
    print('2 - percorrer')
    print('3 - adicionar no final')
    print('4 - média de gol dos jogadores')
    print('5 - sair')
    opc = int(input('Digite a opção: '))
    return opc

def main():
    lista = None
    opc = 0

    while opc != 5:
        opc = menu()

        if opc == 1:
            nome = input('Digite o nome do jogador: ')
            gol = int(input('Digite a quantidade de gol: '))
            lista = adicionar_inicio(lista, nome, gol)
        elif opc == 2:
            percorrer(lista)
        elif opc == 3:
            nome = input('Digite o nome do jogador: ')
            gol = int(input('Digite a quantidade de gol: '))
            lista = adicionar_final(lista, nome, gol)
        elif opc == 4:
            media_gol(lista)
        elif opc == 5:
            print('Sair..')

main()
