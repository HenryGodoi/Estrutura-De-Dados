class No():
    def __init__(self, nome, resp):
        self.nome = nome
        self.resp = resp
        self.proximo = None
    
def inserir(lista, nome , resp):
    no = No(nome, resp)

    if lista is None:
        lista = no
        return lista
    
    no.proximo = lista
    lista = no
    return lista

def remover(lista, nome):
    aux = lista
    
    if lista.nome == nome:
        if lista.proximo == None:
            return None
        else:
            lista = lista.proximo
            return lista

    while aux != None:
        if aux.proximo.nome == nome:
            aux.proximo = aux.proximo.proximo
            return lista
        aux = aux.proximo

def percorrer(lista):
    aux = lista
    
    while aux != None:
        print(f'- {aux.nome} (responsável: {aux.resp})')
        aux = aux.proximo
    
lista = None
lista = inserir(lista, 'Planejamento do Produto', 'Ana')
lista = inserir(lista, 'Implementação do BackEnd', 'João')
lista = inserir(lista, 'Testes Automatizados', 'Carla')
percorrer(lista)
lista = remover(lista, 'Planejamento do Produto')
percorrer(lista)
