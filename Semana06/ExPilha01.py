
class No:
    def __init__(self, operacao):
        self.operacao = operacao
        self.proximo = None

def inserir(pilha, operacao):
    novo = No(operacao)

    if pilha is None:
        pilha = novo
        return pilha

    novo.proximo = pilha
    pilha = novo
    return pilha

def remover(pilha):
    pilha = pilha.proximo
    return pilha

def topo(pilha):
    print(f'Última operação inserida: {pilha.operacao}')

def pendentes(pilha):
    aux = pilha
    contador = 1

    if aux.proximo is None:
        print(f'Resta {contador} operação pendente')
        return pilha

    while aux != None:
        contador += 1
        aux = aux.proximo

    contador -= 1

    print(f'Resta {contador} operações pendentes')
    return pilha

def menu():
    print('1 - Inserir operação')
    print('2 - Retirar operação')
    print('3 - Mostrar o Topo da Pilha')
    print('4 - Mostrar pendentes')
    print('5 - Sair')
    opc = int(input('Digite a opção: '))
    return opc

def main():
    pilha =  None
    opc = 0

    while opc != 5:
        opc = menu()

        if opc == 1:
            operacao = input('Digite a operação: ')
            pilha = inserir(pilha, operacao)
        elif opc == 2:
            pilha = remover(pilha)
        elif opc == 3:
            pilha = topo(pilha)
        elif opc == 4:
            pilha = pendentes(pilha)
        elif opc == 5:
            print('Saindo..')

main()
