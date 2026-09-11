
class No:
    def __init__(self, nome):
        self.nome = nome
        self.proximo = None
        self.anterior = None

def inserir(fila_inicio, fila_fim, nome):
    novo = No(nome)

    if fila_inicio is None:
        fila_inicio = novo
        fila_fim = novo
        return fila_inicio, fila_fim

    fila_fim.proximo = novo
    novo.anterior = fila_fim
    fila_fim = novo
    return fila_inicio, fila_fim

def remover(fila_inicio, fila_fim):
    aux = fila_inicio
    contador = 0

    if fila_inicio is None:
        print('Fila vazia')
        return None, None

    if fila_inicio == fila_fim:
        print(f'Chamado do {fila_inicio.nome} foi atentido')
        print('Não há nenhum chamado na fila')

    print(f'Chamado do {fila_inicio.nome} foi atentido')
    fila_inicio = fila_inicio.proximo
    print(f'Próximo chamado: {fila_inicio.nome}')

    while aux != None:
        contador += 1
        aux = aux.proximo
        
    contador -= 1

    print(f'restam ao total {contador} chamados')

    return fila_inicio, fila_fim

def menu():
    print('1 - Cadastrar um chamado')
    print('2 - Atender um chamado')
    print('3 - Sair')
    opc = int(input('Digite a opção: '))
    return opc

def main():
    fila_inicio = None
    fila_fim = None
    opc = 0

    while opc != 3:
        opc = menu()

        if opc == 1:
            nome = input('Digite o nome do cliente: ')
            fila_inicio, fila_fim = inserir(fila_inicio, fila_fim, nome)
        elif opc == 2:
            fila_inicio, fila_fim = remover(fila_inicio, fila_fim)
        elif opc == 3:
            print('Saindo..')

main()
