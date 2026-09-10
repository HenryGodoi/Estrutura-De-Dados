
class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None
        self.anterior = None

def inserir(fila_inicio,fila_fim, dado):
    novo = No(dado)

    if fila_inicio == None:
        fila_inicio = novo
        fila_fim = novo
        return fila_inicio, fila_fim

    fila_fim.proximo = novo
    novo.anterior = fila_fim
    fila_fim = novo
    return fila_inicio, fila_fim

def listar(fila_inicio):
    aux = fila_inicio
    contador = 1

    if fila_inicio == None:
        print('Lista vazia')
        return

    while aux != None:
        print(f'{contador} = {aux.dado}')
        contador += 1
        aux = aux.proximo

def remover(fila_inicio, fila_fim):
    if fila_inicio is None:
        print('Fila vazia')
        return None, None

    if fila_inicio == fila_fim:
        print('Único elemento da fila removido')
        return None, None

    fila_inicio = fila_inicio.proximo
    fila_inicio.anterior = None
    return fila_inicio, fila_fim

def menu():
    print('1 - Inserir na fila')
    print('2 - Listar fila')
    print('3 - Remover da fila')
    print('4 - Sair')
    opc = int(input('Digite a opção: '))
    return opc

def main():
    fila_inicio = None
    fila_fim = None
    opc = 0 

    while opc != 4:
        opc = menu()

        if opc == 1:
            dado = int(input('Digite o dado: '))
            fila_inicio, fila_fim = inserir(fila_inicio, fila_fim, dado)
        elif opc == 2:
            listar(fila_inicio)
        elif opc == 3:
            fila_inicio, fila_fim = remover(fila_inicio, fila_fim)
        elif opc == 4:
            print('Saindo..')
        else:
            print('Opção inválida, tente novamente.')

main()
