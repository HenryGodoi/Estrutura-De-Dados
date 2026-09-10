class No:
    def __init__(self, nome, idade, prioridade):
        self.nome = nome
        self.idade = idade
        self.prioridade = prioridade
        self.proximo = None
        self.anterior = None

def inserir(lista, nome, idade, prioridade):
    no = No(nome, idade, prioridade)

    if lista == None:
        no.proximo = no
        no.anterior = no
        lista = no
        return lista

    no.proximo = lista
    no.anterior = lista.anterior
    lista.anterior.proximo = no
    lista.anterior = no
    lista = no
    return lista

def listar(lista):
    aux = lista

    if lista == None:
        print('Fila Vazia')
        return

    print('-- Fila de Pacientes --')
    while True:
        print(f'- {aux.nome} | Idade: {aux.idade} | Prioridade: {aux.prioridade}')

        if aux.proximo == lista:
            return
        aux = aux.proximo

def excluir(lista, nome):
    aux = lista

    if lista == None:
        print('Fila Vazia')
        return lista

    while True:
        if aux.nome == nome:
            if aux.proximo == aux:
                print(f'Único paciente ({nome}) removido da fila')
                return None
            elif aux == lista: 
                lista.proximo.anterior = lista.anterior
                lista.anterior.proximo = lista.proximo
                lista = lista.proximo
                print(f'Paciente {nome} removido da fila')
                return lista
            else: 
                aux.proximo.anterior = aux.anterior
                aux.anterior.proximo = aux.proximo
                print(f'Paciente {nome} removido da fila')
                return lista
            
        elif aux.proximo == lista:
            print('Paciente não encontrado')
            return lista
        aux = aux.proximo

def simular_atendimento(lista):
    if lista == None:
        print('Não há pacientes para atender.')
        return None

    print('\n--- Iniciando Triagem de Atendimentos ---')
    prioridades = ['emergência', 'urgente', 'normal']
    
    for prio in prioridades:
        achou = True
        
        while achou and lista != None:
            achou = False
            aux = lista
            
            while True:
                if aux.prioridade == prio:
                    print(f'\n🩺 ATENDENDO: {aux.nome} | Prioridade: {aux.prioridade}')
                    lista = excluir(lista, aux.nome)
                    achou = True
                    break 
                
                if aux.proximo == lista:
                    break
                aux = aux.proximo
                
    print('Todos os pacientes foram atendidos.')
    return lista

def menu():
    print('1 - Inserir paciente')
    print('2 - Listar roda (Fila atual)')
    print('3 - Retirar paciente (Desistência/Erro)')
    print('4 - Simular atendimento')
    print('5 - Sair')
    opc = int(input('Digite a opção: '))
    return opc

def main():
    lista = None
    opc = 0

    while opc != 5:
        opc = menu()
        
        if opc == 1:
            nome = input('Digite o nome do paciente: ')
            idade = int(input('Digite a idade: '))
            prioridade = input('Digite a prioridade (emergência, urgente, normal): ').lower()
            lista = inserir(lista, nome, idade, prioridade)
        elif opc == 2:
            listar(lista)
        elif opc == 3:
            nome = input('Digite o nome do paciente para remover: ')
            lista = excluir(lista, nome)
        elif opc == 4:
            lista = simular_atendimento(lista)
        elif opc == 5:
            print('Saindo...')

main()
