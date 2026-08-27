class No():
    def __init__(self, id, nome, artista, duracao):
        self.id = id
        self.nome = nome
        self.artista = artista
        self.duracao = duracao
        self.proximo = None
        self.anterior = None

def menu():
    print('--- MENU DA PLAYLIST ---')
    print('1 - Adicionar música na playlist')
    print('2 - Listar todas as músicas')
    print('3 - Remover música')
    print('4 - Buscar música (por nome ou artista)')
    print('5 - Mostrar a duração total da playlist')
    print('6 - Navegar (Avançar / Voltar)')
    print('7 - Sair')
    opc = int(input("Digite a opção: "))
    return opc

def inserir(lista, id, nome, artista, duracao):
    novo = No(id, nome, artista, duracao)

    if lista == None:
        lista = novo
        return lista
    
    novo.proximo = lista
    lista.anterior = novo
    lista = novo
    return lista

def listar(lista):
    aux = lista

    if lista == None:
        print('Playlist Vazia')
        return

    while aux != None:
        print(f'- ID: {aux.id} | Música: {aux.nome} | Artista: {aux.artista} | Duração: {aux.duracao} min')
        aux = aux.proximo

def remover(lista, id):
    aux = lista

    if lista == None:
        print('Playlist Vazia')
        return lista

    while aux != None:
        if aux.id == id:
            if aux.proximo == None and aux.anterior == None: 
                lista = None
                return lista
            elif aux == lista: 
                lista = lista.proximo
                lista.anterior = None
                return lista
            elif aux.proximo == None: 
                aux.anterior.proximo = None
                return lista

            aux.proximo.anterior = aux.anterior
            aux.anterior.proximo = aux.proximo
            return lista
                
        aux = aux.proximo
    
    print('Música não encontrada para remoção!')
    return lista

def buscar_musica(lista):
    print('--- MENU DE BUSCA ---')
    print('1 - Buscar por Nome da música')
    print('2 - Buscar por Artista')
    opc_busca = int(input("Digite a opção: "))
    
    aux = lista

    if opc_busca == 1:
        nome_busca = input('Digite o nome da música: ')
        while aux != None:
            if aux.nome == nome_busca:
                print('--------------------')
                print('- ID:', aux.id)
                print('- Música:', aux.nome)
                print('- Artista:', aux.artista)
                print('- Duração:', aux.duracao, 'min')
                print('--------------------')
                return
            aux = aux.proximo
            
    elif opc_busca == 2:
        artista_busca = input('Digite o nome do artista: ')
        while aux != None:
            if aux.artista == artista_busca:
                print('--------------------')
                print('- ID:', aux.id)
                print('- Música:', aux.nome)
                print('- Artista:', aux.artista)
                print('- Duração:', aux.duracao, 'min')
                print('--------------------')
                return 
            aux = aux.proximo
            
    else:
        print('Opção inválida!')
        return

    print('Música não encontrada na playlist.')

def duracao_total(lista):
    aux = lista
    total = 0.0

    if lista == None:
        print('Playlist Vazia. Duração total: 0 minutos.')
        return

    while aux != None:
        total = total + aux.duracao
        aux = aux.proximo
    
    print(f'Duração total da playlist: {total:.2f} minutos.')

def navegar(atual):
    if atual == None:
        print('Playlist Vazia ou nenhuma música selecionada.')
        return None
    
    opc_nav = 0
    while opc_nav != 3:
        print('--- REPRODUZINDO AGORA ---')
        print(f'Tocando: {atual.nome} - {atual.artista} ({atual.duracao} min)')
        print('1 - Avançar para a próxima música')
        print('2 - Voltar para a música anterior')
        print('3 - Sair da navegação')
        opc_nav = int(input('Opção: '))

        if opc_nav == 1:
            if atual.proximo != None:
                atual = atual.proximo
            else:
                print('-> Fim da playlist. Você já está na última música.')
        elif opc_nav == 2:
            if atual.anterior != None:
                atual = atual.anterior
            else:
                print('-> Início da playlist. Você já está na primeira música.')
        elif opc_nav == 3:
            print('Voltando ao menu principal...')
            return atual
        else:
            print('Opção inválida.')
            
    return atual

def main():
    lista = None
    atual = None
    opc = 0

    while (opc != 7):
        opc = menu()

        if opc == 1:
            id = int(input('Inserir ID da música: '))
            nome = input('Inserir Nome da música: ')
            artista = input('Inserir Artista: ')
            duracao = float(input('Inserir Duração (em minutos): '))
            lista = inserir(lista, id, nome, artista, duracao)
            print('Música adicionada com sucesso!')  
        elif opc == 2:
            listar(lista)
        elif opc == 3:
            id = int(input('Digite o ID da música que será removida: '))
            lista = remover(lista, id)
            atual = lista 
        elif opc == 4:
            buscar_musica(lista)
        elif opc == 5:
            duracao_total(lista)
        elif opc == 6:
            if atual == None and lista != None:
                atual = lista
            atual = navegar(atual)
        elif opc == 7:
            print('Saindo...')
        else:
            print('Opção inválida, tente novamente.')

main()
