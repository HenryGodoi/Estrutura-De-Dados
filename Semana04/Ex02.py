class No:
    def __init__(self, codigo, nome, idade, prioridade):
        self.codigo = codigo
        self.nome = nome
        self.idade = idade
        self.prioridade = prioridade
        self.proximo = None
        self.anterior = None
    
def menu():
    print('- Cadastrar um paciente')
    print('- Remover um paciente após atendimento')
    print('- Localizar um paciente')
    print('- Atender um paciente mais urgente')
    print('- Listar pacientes do primeiro até o último')
    print('- Listar todos os pacientes por prioridade')
    print('- Listar pacientes do último até o primeiro')
    print('- Quantos pacientes aguardam atendimento')
    print('- Sair')
    opc = int(input("Digite a Opção: "))
    return opc

def cadastrar(lista, codigo, nome, idade, prioridade):
    novo = No(codigo, nome, idade, prioridade)
    
    if lista == None:
            lista = novo
            return lista
    
    novo.proximo = lista
    lista.anterior = novo
    lista = novo
    return lista

def remover(lista, codigo):
    aux = lista
    
    if lista == None:
        print('Lista vazia')
        
    while aux != None:
        if aux.codigo == codigo:
            if aux.proximo == aux.anterior == None:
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
    
def localizar(lista, codigo):
    aux = lista
    
    while aux != None:
        if aux.codigo == codigo:
            print(f'- Código: {aux.codigo}')
            print(f'- Nome: {aux.nome}')
            print(f'- Idade: {aux.idade}')
            print(f'- Prioridade: {aux.prioridade}')
        aux = aux.proximo

def atender_prioridade(lista):    
    ordem = [
        ["EMERGÊNCIA", "EMERGENCIA"],
        ["MUITOURGENTE"],
        ["URGENTE"],
        ["POUCOURGENTE"],
        ["NÃOURGENTE", "NAOURGENTE"]
    ]

    for nivel in ordem:
        aux = lista
        while aux:
            if aux.prioridade in nivel:
                print(f"Paciente atendido: {aux.codigo} | {aux.nome} ({aux.prioridade})")
                return remover(lista, aux)
            aux = aux.proximo

def listar_primeiro(lista):
    aux = lista

    if lista == None:
        print('Lista Vazia')
        return

    while aux != None:
        print('')
        print(f'- Código: {aux.codigo}')
        print(f'- Nome: {aux.nome}')
        print(f'- Idade: {aux.idade}')
        print(f'- Prioridade: {aux.prioridade}')
        aux = aux.proximo

def listar_prioridade(lista, prioridade):
    aux = lista
    
    if lista == None:
        print('Lista Vazia')
        return

    while aux != None:
        if aux.prioridade == prioridade:
            print('')
            print(f'- Código: {aux.codigo}')
            print(f'- Nome: {aux.nome}')
            print(f'- Idade: {aux.idade}')
            print(f'- Prioridade: {aux.prioridade}')
        aux = aux.proximo

def listar_ultimo(lista):
    aux = lista
    
    if lista == None:
        print('Lista Vazia')
        return
    
    while aux.proximo:
        aux = aux.proximo
    while aux:
        print('')
        print(f'- Código: {aux.codigo}')
        print(f'- Nome: {aux.nome}')
        print(f'- Idade: {aux.idade}')
        print(f'- Prioridade: {aux.prioridade}')
        aux = aux.anterior

def aguarda(lista):
    aux = lista
    contador = 0
    
    while aux != None:
        contador += 1
        aux = aux.proximo
    
    print(f'No total são {contador} pacientes aguardando')

def main():
    lista = None
    opc = 0
    
    while opc != 9:
        opc = menu()
        
        if opc == 1:
            codigo = int(input('Digite o código do paciente: '))
            nome = input('Digite o nome do paciente: ')
            idade = int(input("Digite a idade do paciente: "))
            print("-- classificação --")
            print("- Emergência")
            print("- Muito urgente")
            print("- Urgente")
            print("- Pouco urgente")
            print("- Não urgente")
            prioridade = input('Digite a prioridade do paciente').replace(" ", "").upper()
            lista = cadastrar(lista, codigo, nome, idade, prioridade)
        elif opc == 2:
            codigo = int(input('Digite o código do paciente que será removido: '))
            lista = remover(lista, codigo)
        elif opc == 3:
            codigo = int(input('Digite o código do paciente: '))
            lista = localizar(lista, codigo)
        elif opc == 4:
            lista = atender_prioridade(lista)
        elif opc == 5:
            lista = listar_primeiro(lista)
        elif opc == 6:
            prioridade = input('Digite a prioridade dos pacientes: ')
            lista = listar_prioridade(lista, prioridade)
        elif opc ==  7:
            lista = listar_ultimo(lista)
        elif opc == 8:
            lista = aguarda(lista)
        elif opc == 9:
            print('Saindo..')

main()
