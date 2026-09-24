class No:
    def __init__(self, usuario, tempo):
        self.usuario = usuario
        self.tempo = tempo
        self.proximo = None

def enfileirar(inicio, fim, usuario, tempo):
    novo = No(usuario, tempo)
    
    if inicio is None:
        inicio = novo
        fim = novo
        return inicio, fim
    
    fim.proximo = novo
    fim = novo
    return inicio, fim

def desenfileirar(inicio, fim):
    if inicio == None:
        print('Fila vazia')
        return inicio, fim
        
    inicio = inicio.proximo
        
    return inicio, fim

def percorrer(inicio):
    aux = inicio
    
    if aux == None:
        print('Fila vazia')
        return 
    while aux != None:
        print(f'- {aux.usuario} (Tempo: {aux.tempo} min)')
        aux = aux.proximo

def frente(inicio):
    if inicio == None:
        print('Fila vazia')
    else:
        print(f'Próximo a ser atendido: {inicio.usuario} (Tempo: {inicio.tempo} min)')

def esta_vazia(inicio):
    if inicio == None:
        print('Fila está vazia')
    else:
        print('Fila não está vazia')

def tamanho(inicio):
    aux = inicio
    contador = 0
    
    while aux != None:
        contador += 1
        aux = aux.proximo
    
    print(f'a quantidade de elementos armazenados é: {contador}')

def media_tempo(inicio):
    aux = inicio
    soma = 0
    contador = 0
    
    if aux == None:
        print('Fila vazia')
        return
        
    while aux != None:
        soma += aux.tempo
        contador += 1
        aux = aux.proximo
    
    media = (soma/contador)
    print(f'A média do tempo de espera é: {media:.2f} min')

def menu():
    print('1 - Enfileirar')
    print('2 - Desenfileirar')
    print('3 - Percorrer')
    print('4 - Frente')
    print('5 - Está vazia?')
    print('6 - Tamanho')
    print('7 - Média de Tempo')
    print('8 - Sair')
    opc = int(input('Digite a Opção: '))
    return opc

def main():
    inicio = None
    fim = None
    opc = 0

    while opc != 8:
        opc = menu()

        if opc == 1:
            usuario = input('Digite o nome do usuário: ')
            tempo = float(input('Digite o tempo de espera: '))
            inicio, fim = enfileirar(inicio, fim, usuario, tempo)
        elif opc == 2:
            inicio, fim = desenfileirar(inicio, fim)
        elif opc == 3:
            percorrer(inicio)
        elif opc == 4:
            frente(inicio)
        elif opc == 5:
            esta_vazia(inicio)
        elif opc == 6:
            tamanho(inicio)
        elif opc == 7:
            media_tempo(inicio)
        elif opc == 8:
            print('Saindo..')

main()
