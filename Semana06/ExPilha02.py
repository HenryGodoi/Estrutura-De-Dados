
class No:
    def __init__(self, carro):
        self.carro = carro
        self.proximo = None
        
def inserir(pilha, carro):
    no = No(carro)
        
    no.proximo = pilha
    pilha = no
    return pilha

def mostrar_retirados(retirados):
    print("Carros retirados:")
    
    for carro in retirados:
        print(f"- {carro}")

def garagem(pilha):
    print("Carros na garagem:")
    atual = pilha
    while atual is not None:
        print(f"- {atual.carro}")
        atual = atual.proximo

def remover(pilha, car):
    retirados = []
    aux = pilha

    while aux is not None:
        retirados.append(aux.carro)

        if aux.carro == car:
            mostrar_retirados(retirados)
            garagem(aux.proximo)
            return aux.proximo

        aux = aux.proximo    

    print(f"O carro '{car}' não foi encontrado na garagem!")
    garagem(pilha)
    return pilha

def menu():
    print('1 - remover carro')
    print('2 - sair')     
    opc = int(input('Digite a opção: '))
    return opc

def main():
    pilha = None
    opc = 0
    
    carros = [
        "ford", "lancer", "honda", "hb20", "gol", "onix", "civic",
        "corolla", "hilux", "kwid", "tracker", "compass", "renegade",
        "argo", "mobi", "sandero", "logan", "cronos", "polo", "virtus"
    ]

    for carro in carros:
        pilha = inserir(pilha, carro)
        
    while opc != 2:
        opc = menu()

        if opc == 1:
            car_remover = input('Digite o carro para remover: ')
            pilha = remover(pilha, car_remover)
        if opc == 2:
            print('Saindo...')

main()
