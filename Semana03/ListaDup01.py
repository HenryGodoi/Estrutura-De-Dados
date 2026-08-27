class No():
    def __init__(self, id, nome):
        self.id = id
        self.nome = nome
        self.proximo = None
        self.anterior = None

def menu():
    print('--- MENU PRINCIPAL ---')
    print('1 - Inserir')
    print('2 - Listar')
    print('3 - Remover')
    print('4 - Verificar se  existe')
    print('5 - Sair')
    opc = int(input("Digite a opção: "))
    return opc

def inserir(lista, id, nome):
    novo = No(id, nome)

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
        print('Lista Vazia')
        return

    while aux != None:
        print(f'- Nome: {aux.nome}, ID: {aux.id}')
        aux = aux.proximo

def remover(lista, id):
    aux = lista

    if lista == None:
        print('Lista Vazia')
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
    
    print('Não foi encontrado para remoção!')
    return lista

def verificar_existe(lista):
    print('--- MENU DE BUSCA ---')
    print('1 - Buscar por Nome')
    print('2 - Buscar por Identificador (ID)')
    opc_busca = int(input("Digite a opção: "))
    
    aux = lista

    if opc_busca == 1:
        nome_busca = input('Digite o nome que deseja buscar: ')
        while aux != None:
            if aux.nome == nome_busca:
                print('--------------------')
                print('- ID:', aux.id)
                print('- Nome:', aux.nome)
                print('--------------------')
                return
            aux = aux.proximo
            
    elif opc_busca == 2:
        id_busca = int(input('Digite o ID que deseja buscar: '))
        while aux != None:
            if aux.id == id_busca:
                print('--------------------')
                print('- ID:', aux.id)
                print('- Nome:', aux.nome)
                print('--------------------')
                return 
            aux = aux.proximo
            
    else:
        print('Opção inválida!')
        return

    print('Nó não existe na lista.')

def main():
    lista = None
    opc = 0

    while (opc != 5):
        opc = menu()

        if opc == 1:
            id = int(input('Inserir identificador(ID): '))
            nome = input('Inserir Nome: ')
            lista = inserir(lista, id, nome)
            print('Inserido com sucesso!')
        elif opc == 2:
            listar(lista)
        elif opc == 3:
            id = int(input('Digite o ID que será removido: '))
            lista = remover(lista, id)
        elif opc == 4:
            verificar_existe(lista)
        elif opc == 5:
            print('Saindo...')
        else:
            print('Opção inválida, tente novamente.')

main()
