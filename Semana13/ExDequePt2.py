
class No:
    def __init__(self, viajante):
        self.viajante = viajante
        self.proximo = None
        self.anterior = None
        
class Deque:
    def __init__(self):
        self.head = None
        self.tail = None
    
    def adicionar_inicio(self, viajante):
        novo = No(viajante)
        
        if self.head is None:
            self.head = self.tail = novo
        
        novo.proximo = self.head
        self.head.anterior = novo
        self.head = novo

    def adicionar_fim(self, viajante):
        novo = No(viajante)
        
        if self.tail is None:
            self.tail = self.head = novo
        
        novo.anterior = self.tail
        self.tail.proximo = novo
        self.tail = novo

    def remover_inicio(self):
        if self.head is None:
            print('Não tem viajante na fila')
        elif self.head == self.tail:
            self.head = self.tail = None
            def contagem_regressiva(n):
                if n < 0:
                    print("Viagem no tempo iniciada!")
                    return
                print(n ,'segundo')
                contagem_regressiva(n - 1)
                
            n = int(input('Diga quantos segundos para a viagem iniciar: '))
            contagem_regressiva(n)
            
        else:
            self.head = self.head.proximo
            self.head.anterior = None
            
            def contagem_regressiva(n):
                if n < 0:
                    print("Viagem no tempo iniciada!")
                    return
                print(n ,'segundo')
                contagem_regressiva(n - 1)
                
            n = int(input('Diga quantos segundos para a viagem iniciar: '))
            contagem_regressiva(n)

    def remover_fim(self):
        if self.tail is None:
            print('Não tem viajante')
        elif self.tail == self.head:
            self.tail = self.head = None
            def contagem_regressiva(n):
                if n < 0:
                    print("Viagem no tempo iniciada!")
                    return
                print(n ,'segundo')
                contagem_regressiva(n - 1)
                
            n = int(input('Diga quantos segundos para a viagem iniciar: '))
            contagem_regressiva(n)
            
        else:
            self.tail = self.tail.anterior
            self.tail.proximo = None
            
            def contagem_regressiva(n):
                if n < 0:
                    print("Viagem no tempo iniciada!")
                    return
                print(n ,'segundo')
                contagem_regressiva(n - 1)
                
            n = int(input('Diga quantos segundos para a viagem iniciar: '))
            contagem_regressiva(n)
                    

    def apresentar_fila(self):
        aux = self.head
        
        if self.head is None:
            print('Não tem ninguém na fila')
        elif self.head == self.tail:
            print('Existe apenas um viajante na fila:', self.head.viajante)
        else:
            while aux != None:
                if aux == self.head:
                    print('Primeiro da fila: ', aux.viajante)
                elif aux.proximo == None:
                    print('Ultimo da fila:', aux.viajante)
                else:
                    print(aux.viajante)

                aux = aux.proximo
            
def menu():
    print('1 - Adicionar viajante no início da fila')
    print('2 - Adicionar viajante no final da fila')
    print('3 - Enviar viajante do início para a missão')
    print('4 - Enviar viajante do final para a missão')
    print('5 - Apresentar fila de viajantes')
    print('6 - Sair')
    opc = int(input('Digite a sua opção: '))
    return opc

def main():
    opc = 0
    deque = Deque()
    
    while opc != 6:
        opc = menu()
        
        if opc == 1:
            viajante = input('Digite o nome do viajante: ')
            deque.adicionar_inicio(viajante)
        elif opc == 2:
            viajante = input('Digite o nome do viajente: ')
            deque.adicionar_fim(viajante)
        elif opc == 3:
            deque.remover_inicio()
        elif opc == 4:
            deque.remover_fim()
        elif opc == 5:
            deque.apresentar_fila()
        elif opc == 6:
            print('Saindo...')

main()
