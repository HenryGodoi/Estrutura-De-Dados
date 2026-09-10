import random

class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None
        self.anterior = None

def inserir_final(lista, dado):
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
    return lista

def listar(lista):
    aux = lista

    if lista == None:
        print('Nenhum guerreiro na roda.')
        return

    print("Roda atual: ", end="")
    while True:
        print(f'[{aux.dado}]', end=" ")
        if aux.proximo == lista:
            break
        aux = aux.proximo
    print()

def excluir(lista, dado):
    aux = lista

    if lista == None:
        return None

    while True:
        if aux.dado == dado:
            if aux.proximo == aux: 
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
            return lista
        
        aux = aux.proximo

def main():
    lista = None
    
    print('ROLETA RUSSA')
    
    qtd = int(input('Digite a quantidade inicial de guerreiros na taverna: '))
    
    if qtd <= 1:
        print('É necessário mais de 1 guerreiro para que o jogo aconteça')
        return

    for i in range(1, qtd + 1):
        lista = inserir_final(lista, i)
        
    restantes = qtd
    aux = lista
    
    print('\nO jogo irá começar.')
    listar(lista)
    print('-' * 30)

    while restantes > 1:
        passos = random.randint(1, restantes)
        
        for _ in range(passos - 1):
            aux = aux.proximo
            
        eliminado = aux.dado
        print(f'O Guerreiro {eliminado} foi eliminado')
        
        proximo_guerreiro = aux.proximo
        
        lista = excluir(lista, eliminado)
        aux = proximo_guerreiro
        restantes -= 1
        
        listar(lista)
        print('-' * 30)
        
    print(f'\nO sobrevivente foi {lista.dado}!\n')

main()
