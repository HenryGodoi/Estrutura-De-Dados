class No:
    def __init__(self, cliente):
        self.cliente = cliente
        self.proximo = None
        self.anterior = None

class Deque:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0

    def inserir_inicio(self, cliente):
        novo = No(cliente)

        if self.inicio is None:  
            self.inicio = self.fim = novo
        else:
            novo.proximo = self.inicio
            self.inicio.anterior = novo
            self.inicio = novo
        self.tamanho += 1
        print("Cliente preferencial:", cliente, ", ele entrou no início da fila")

    def inserir_fim(self, cliente):
        novo = No(cliente)

        if self.fim is None:
            self.inicio = self.fim = novo
        else:
            novo.anterior = self.fim
            self.fim.proximo = novo
            self.fim = novo
        self.tamanho += 1
        print("Cliente comum:", cliente, ", ele entrou no fim da fila")

    def remover_inicio(self):
        if self.inicio is None:
            print("Nenhum cliente na fila")
            return
        atendido = self.inicio.cliente
        self.inicio = self.inicio.proximo
        if self.inicio:
            self.inicio.anterior = None
        else:  
            self.fim = None
        self.tamanho -= 1
        print("Cliente atendido:", atendido)

    def listar(self):
        if self.inicio is None:
            print("Fila vazia")
            return
        aux = self.inicio
        posicao = 1
        print("Ordem de atendimento:")
        while aux is not None:
            print(posicao, "-", aux.cliente)
            aux = aux.proximo
            posicao += 1
        print()

def main():
    opcao = 0
    deque = Deque()

    while opcao != 4:
        print("1 - Entrada de cliente comum")
        print("2 - Entrada de cliente preferencial")
        print("3 - Atender cliente")
        print("4 - Sair")
        opcao = int(input("Qual a opção: "))

        if opcao == 1:
            nome = input("Nome do cliente comum: ")
            deque.inserir_fim(nome)
        elif opcao == 2:
            nome = input("Nome do cliente preferencial: ")
            deque.inserir_inicio(nome)
        elif opcao == 3:
            deque.remover_inicio()
        elif opcao == 4:
            print("Saindo..")

        if opcao in (1, 2, 3):
            deque.listar()  
main()
