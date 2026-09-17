class No:
    def __init__(self, chamado):
        self.chamado = chamado
        self.proximo = None
        self.anterior = None

def menu():
    print('1 - Inserir')
    print('2 - Remover')
    print('3 - Mostrar')
    print('4 - Sair')
    opc = int(input('Digite a opção: '))
    return opc

def inserir(inicio, fim, chamado):
    novo = No(chamado)

    if inicio is None:
        inicio, fim = novo
        return inicio, fim

    fim.proximo = novo
    novo.anterior = fim
    fim = novo
    return inicio, fim

def remover(inicio, fim):
    if inicio is None:
        print('Fila vazia')
        return

    if inicio == fim:
        print('Único elemento da fila')
        return None, None

    inicio = inicio.proximo
    inicio.anterior = None
    return inicio, fim 

def main():
    opc = 0
    inicio = None
    fim = None

    while opc != 4:
        opc = menu()
