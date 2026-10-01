class No: 
    def __init__(self, id, nome):
        self.id = id
        self.nome = nome
        self.status = True
        self.proximo = None
        self.anterior = None
        
def inserir(lista, id, nome):
    no = No(id, nome)
    
    if lista is None:
        lista = no
        return lista
    
    lista.anterior = no
    no.proximo = lista
    lista = no
    return lista

def remover(lista, id):
    aux = lista
    
    if lista is None:
        print('')
        return None
                
    while aux != None:
        if aux == id:
            if aux == lista:
                lista = lista.proximo
                return lista
            elif aux.proximo == None:
                aux.anterior.proximo = None
                return lista
            else:
                aux.proximo.anterior = aux.anterior
                aux.anterior.proximo = aux.proximo
                return lista
        aux = aux.proximo
        
def booleano(lista):
    aux = lista
    
    while aux != None:
        if aux.status == True:
            aux.status = False
            return lista
        elif aux.status == False:
            aux.status = True
            return lista
        
        aux = aux.proximo
        
def percorrer(lista):
    aux = lista
    
    opc = int(input('1 - Frente, 2- Trás'))
    
    if opc == 1:
        while aux != None:
            print(aux.id, aux.nome,aux.status)
            aux = aux.proximo
    elif opc == 2:
        while aux != None:
            aux = aux.proximo
        aux = aux.anterior
        while aux != None:
            print(aux.id,aux.nome,aux.status)
            aux = aux.anterior
