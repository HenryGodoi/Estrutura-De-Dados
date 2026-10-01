class No:
    def __init__(self, nome, duracao, ambiente):
        self.nome = nome
        self.duracao = duracao
        self.ambiente = ambiente
        self.status = True
        self.proximo = None
        self.anterior = None

def menu():
    print('1')
    print('2')
    print('3')
    print('4')
    print('5')
    print('6')
    print('7')
    opc = int(input(''))
    return opc

def inserir(lista, nome, duracao, ambiente):
    no = No(nome, duracao, ambiente)
    
    if lista is None:
        lista = no
        lista.proximo = lista
        
    no.proximo = lista
    no.anterior = lista.anterior
    lista.anterior.proximo = no
    lista.anterior = no
    lista = no
    return no

def listar(lista):
    aux1 = lista
    aux2 = lista
    aux3 = lista
    aux4 = lista
    
    print('1 - listar deploys, em ordem de ambiente')
    print('2 - liistar apenas deploys ativos')
    opc = int(input('Digite a opção: '))
    
    if lista is None:
        print('Vazia')
        return list
    
    if opc == 1:
        while True:
            if aux1.ambiente == 'Teste':
                print('-', aux1.nome,aux1.duracao,aux1.ambiente,aux1.status)
            if aux1.proximo == lista:
                break
            aux1 = aux1.proximo
                
        while True:
            if aux2.ambiente == 'Homologação':
                print('-', aux2.nome, aux2.duracao, aux2.ambiente, aux2.status)
            if aux2.proximo == lista:
                break
            aux2 = aux2.proximo
        
        while True:
            if aux3.ambiente == 'Produção':
                print('-', aux3.nome, aux3.duracao, aux3.ambiente, aux3.status)
            if aux3.proximo == lista:
                break
            aux3 = aux3.proximo
        return lista
    
    elif opc == 2:
        while True:
            if aux4.status == True:
                print('-', aux4.nome)
                print('-', aux4.duracao)
                print('-', aux4.ambiente)
                print('-', aux4.status)
        
            elif aux4.proximo == lista:
                return lista
            aux4 = aux4.proximo
            
def tempo_total(lista):
    aux = lista
    soma = 0

    if lista is None:
        print('Vazia')
        return 
    
    while True:
        soma += aux.duracao
        
        if aux.proximo == lista:
            print('tempo Total:', soma,'segundos')
            return lista
        aux = aux.proximo

def ativar(lista, nome):
    aux = lista
    
    if lista is None:
        print('Vazia')
        return 
    
    while True:
        if aux.nome == nome:
            aux.status = True
        
        elif aux.proximo == lista:
            return lista
        aux = aux.proximo
        
def desativar(lista, nome):
    aux = lista
    
    if lista is None:
        print('Vazia')
        return 
    
    while True:
        if aux.nome == nome:
            aux.status = False
        
        elif aux.proximo == lista:
            return lista
        aux = aux.proximo
        
def excluir(lista, nome):
    aux = lista
    
    if lista is None:
        print('Vazia')
        return
    
    while True:
        if aux.nome == nome:
            if aux.proximo == aux:
                print('Único elemtno removido')
                return None
            elif aux == lista:
                lista.proximo.anterior = lista.anterior
                lista.anterior.proximo = lista.proximo
                lista = lista.proximo
            else:
                aux.proximo.anterior = aux.anterior
                aux.anterior.proximo = aux.proximo
                return lista
        
        elif aux.proximo == lista:
            print('Dado não encontrado')
            return lista
        aux = aux.proximo

def main():
    lista = None
    opc = 0
    amb = 0
    
    while opc != 7:
        opc = menu()
        
        if opc == 1:
            nome = input('Digite nome:')
            duracao = int(input('Digite:'))
            amb = int(input('1 - Teste, 2 - Homologação, 3 - Produção'))
            if amb == 1:
                ambiente = 'Teste'
            elif amb == 2:
                ambiente = 'Homologação'
            elif amb == 3:
                ambiente = 'Produção'
            lista = (lista, nome, duracao, ambiente)
        elif opc == 2:
            lista = listar(lista)
        elif opc == 4:
            nome = input('Digite:')
            lista = ativar(lista, nome)
        elif opc == 5:
            nome = input('Digite:')
            lista = desativar(lista, nome)
        elif opc == 3:
            lista = tempo_total(lista)
        elif opc == 6:
            nome = input('Digite:')
            lista = excluir(lista, nome)
            
main()
