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
        print("Chamado urgente", cliente, "adicionado no início da fila")

    def inserir_fim(self, cliente):
        novo = No(cliente)

        if self.fim is None:
            self.inicio = self.fim = novo
        else:
            novo.anterior = self.fim
            self.fim.proximo = novo
            self.fim = novo
        self.tamanho += 1
        print("Chamado comum", cliente, "adicionado no fim da fila")

    def remover_inicio(self):
        if self.inicio is None:
            print("Nenhum chamado na fila")
            return
        atendido = self.inicio.cliente
        self.inicio = self.inicio.proximo
        if self.inicio:
            self.inicio.anterior = None
        else:  
            self.fim = None
        self.tamanho -= 1
        print("Atendendo chamado do início:", atendido)

    def remover_fim(self):
        if self.fim is None:
            print("Nenhum chamado na fila")
            return
        atendido = self.fim.cliente
        self.fim = self.fim.anterior
        if self.fim:
            self.fim.proximo = None
        else: 
            self.inicio = None
        self.tamanho -= 1
        print("Atendendo chamado do fim:", atendido)

    def listar(self):
        if self.inicio is None:
            print("Nenhum chamado na fila")
            return
        aux = self.inicio
        posicao = 1
        print("Chamados (inicio -> fim):")
        while aux is not None:
            print(posicao, "-", aux.cliente)
            aux = aux.proximo
            posicao += 1
        print("Total:", self.tamanho)
        print()

def main():
    opcao = 0
    deque = Deque()

    while opcao != 6:
        print("1 - Adicionar chamado comum (fim)")
        print("2 - Adicionar chamado urgente (início)")
        print("3 - Atender chamado do início")
        print("4 - Atender chamado do fim")
        print("5 - Listar chamados")
        print("6 - Sair")
        opcao = int(input("Qual a opção: "))

        if opcao == 1:
            cliente = input("Descrição do chamado comum: ")
            deque.inserir_fim(cliente)
        elif opcao == 2:
            cliente = input("Descrição do chamado urgente: ")
            deque.inserir_inicio(cliente)
        elif opcao == 3:
            deque.remover_inicio()
        elif opcao == 4:
            deque.remover_fim()
        elif opcao == 5:
            deque.listar()
        elif opcao == 6:
            print("Saindo...")

main()
