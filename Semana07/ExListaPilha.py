class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None
        
def empilhar(pilha, dado):
    novo = No(dado)
    
    if pilha is None:
        pilha = novo
        return pilha
    
    novo.proximo = pilha
    pilha = novo
    return pilha

def desempilhar(pilha):
    if pilha == None:
        print('Pilha vazia')
        
    return pilha.proximo

def percorrer(pilha):
    aux = pilha
    
    if aux == None:
        print('Pilha vazia')
        return 
    while aux != None:
        print(f'- {aux.dado}')
        aux = aux.proximo
        
def topo(pilha):
    print(f'{pilha.dado}')

def esta_vazia(pilha):
    if pilha == None:
        print('Pilha está vazia')
    else:
        print('Pilha não está vazia')
        
def tamanho(pilha):
    aux = pilha
    contador = 0
    
    while aux != None:
        contador += 1
        aux = aux.proximo
    
    print(f'a quantidade de elementos armazenados é: {contador}')

def media(pilha):
    aux = pilha
    soma = 0
    contador = 0
    
    while aux != None:
        soma += aux.dado
        contador += 1
        aux = aux.proximo
    
    media = (soma/contador)
    print(f'A média dos valores númericos é: {media}')

def menu():
    print('1 - Empilhar')
    print('2 - Desempilhar')
    print('3 - Percorrer')
    print('4 - Topo')
    print('5 - Está vazia?')
    print('6 - Tamanho')
    print('7 - Média')
    print('8 - Sair')
    opc = int(input('Digite a Opção: '))
    return opc

def main():
    pilha = None
    opc = 0

    while opc != 8:
        opc = menu()

        if opc == 1:
            dado = int(input('Digite o dado: '))
            pilha = empilhar(pilha, dado)
        elif opc == 2:
            pilha = desempilhar(pilha)
        elif opc == 3:
            percorrer(pilha)
        elif opc == 4:
            topo(pilha)
        elif opc == 5:
            esta_vazia(pilha)
        elif opc == 6:
            tamanho(pilha)
        elif opc == 7:
            media(pilha)
        elif opc == 8:
            print('Saindo..')

main()
