class No:
    def __init__(self, jogador):
        self.jogador = jogador
        self.proximo = None
        self.anterior = None

def inserir(fila_inicio, fila_fim, jogador):
    novo = No(jogador)

    if fila_inicio is None:
        fila_inicio = novo
        fila_fim = novo
        return fila_inicio, fila_fim

    fila_fim.proximo = novo
    novo.anterior = fila_fim
    fila_fim = novo
    return fila_inicio, fila_fim


def remover(fila_inicio, fila_fim):
    
    if fila_inicio is None:
        print('Fila vazia')
        return None, None, None

    jogador = fila_inicio.jogador

    if fila_inicio == fila_fim:
        return None, None, jogador

    fila_inicio = fila_inicio.proximo
    fila_inicio.anterior = None
    return fila_inicio, fila_fim, jogador


def listar(fila_inicio):
    aux = fila_inicio
    contador = 1

    if fila_inicio is None:
        print('Fila vazia')
        return

    print('Fila atual:')
    while aux is not None:
        print(f'{contador} - {aux.jogador}')
        contador += 1
        aux = aux.proximo


def mostrar_proximo(fila_inicio):
    
    if fila_inicio is None:
        print('Fila vazia')
    else:
        print(f'Próximo a jogar: {fila_inicio.jogador}')


def rodada(fila_inicio, fila_fim):
    if fila_inicio is None:
        print('Fila vazia, não é possível simular a rodada.')
        return fila_inicio, fila_fim

    fila_inicio, fila_fim, jogador = remover(fila_inicio, fila_fim)
    fila_inicio, fila_fim = inserir(fila_inicio, fila_fim, jogador)

    print(f'{jogador} jogou e foi para o fim da fila.')
    return fila_inicio, fila_fim


def simular_n_rodadas(fila_inicio, fila_fim, n):
    for i in range(1, n + 1):
        print(f'\n--- Rodada {i} ---')
        fila_inicio, fila_fim = rodada(fila_inicio, fila_fim)
        listar(fila_inicio)
    return fila_inicio, fila_fim


def limpar_fila():
    print('Fila limpa.')
    return None, None

def menu():
    print('\n1 - Adicionar jogador')
    print('2 - Simular 1 rodada')
    print('3 - Simular N rodadas')
    print('4 - Mostrar fila')
    print('5 - Mostrar próximo a jogar')
    print('6 - Limpar fila')
    print('7 - Sair')
    opc = int(input('Digite a opção: '))
    return opc

def main():
    fila_inicio = None
    fila_fim = None
    opc = 0

    while opc != 7:
        opc = menu()

        if opc == 1:
            jogador = input('Nome do jogador: ')
            fila_inicio, fila_fim = inserir(fila_inicio, fila_fim, jogador)
        elif opc == 2:
            fila_inicio, fila_fim = rodada(fila_inicio, fila_fim)
        elif opc == 3:
            n = int(input('Quantas rodadas simular: '))
            fila_inicio, fila_fim = simular_n_rodadas(fila_inicio, fila_fim, n)
        elif opc == 4:
            listar(fila_inicio)
        elif opc == 5:
            mostrar_proximo(fila_inicio)
        elif opc == 6:
            fila_inicio, fila_fim = limpar_fila()
        elif opc == 7:
            print('Saindo...')

main()
