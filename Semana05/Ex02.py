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
        return

    while True:
        print(f'- {aux.dado}')

        if aux.proximo == lista:
            return
        aux = aux.proximo

def excluir(lista, dado):
    aux = lista

    if lista == None:
        print('Lista Vazia')
        return lista

    while True:
        if aux.dado == dado:
            if aux.proximo == aux:
                print('Único cliente da roda foi embora')
                return None
            elif aux == lista: 
                lista.proximo.anterior = lista.anterior
                lista.anterior.proximo = lista.proximo
                lista = lista.proximo
                print(f'Cliente {dado} saiu da mesa')
                return lista
            else: 
                aux.proximo.anterior = aux.anterior
                aux.anterior.proximo = aux.proximo
                print(f'Cliente {dado} saiu da mesa')
                return lista
            
        elif aux.proximo == lista:
            print('Cliente não encontrado')
            return lista
        aux = aux.proximo

def simular_passagens(pizza_atual, qtd_passes):
    if pizza_atual == None:
        print('Não há ninguém na roda para segurar a pizza.')
        return None

    for i in range(qtd_passes):
        pizza_atual = pizza_atual.proximo
        print(f'A pizza foi passada para: {pizza_atual.dado}')
        
    return pizza_atual

def menu():
    print('1 - Adicionar cliente')
    print('2 - Listar roda')
    print('3 - Retirar cliente')
    print('4 - Passar a pizza')
    print('5 - Sair')
    opc = int(input('Digite a opção: '))
    return opc

def main():
    lista = None
    pizza_atual = None
    opc = 0

    while opc != 5:
        opc = menu()
        
        if opc == 1:
            dado = input('Digite o nome do cliente: ')
            lista = inserir(lista, dado)
            
            if pizza_atual == None:
                pizza_atual = lista    
        elif opc == 2:
            listar(lista)
            if pizza_atual != None:
                print(f'> A pizza está nas mãos de: {pizza_atual.dado}')
        elif opc == 3:
            dado = input('Digite o nome do cliente que foi embora: ')
            
            if pizza_atual != None and pizza_atual.dado == dado:
                if pizza_atual.proximo == pizza_atual:
                    pizza_atual = None 
                else:
                    pizza_atual = pizza_atual.proximo
                    print(f'A pizza foi passada para {pizza_atual.dado} antes de {dado} sair.')
                    
            lista = excluir(lista, dado)
        elif opc == 4:
            pizza_atual = passar_pizza(pizza_atual)
            else:
                print('Não há ninguém na roda para segurar a pizza.')
        elif opc == 5:
            print('Saindo...')

main()
