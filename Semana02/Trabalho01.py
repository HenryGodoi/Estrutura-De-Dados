
class Produto():
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
        self.quantidade = 0

    def informacoes(self):
        print(f'Nome do produto: {self.nome}')
        print(f'Preço: {self.preco}')
        print(f'Quantidade em estoque: {self.quantidade}')

    def estoque(self, quantidade):
        if self.quantidade == 0:
            self.quantidade = quantidade
        else:
            self.quantidade =+ quantidade

    def vendas(self, quantidade):
        if self.quantidade <= 0:
            print("Erro!, não temos esse produto em estoque.")
        elif self.quantidade < quantidade:
            print("Erro!, você está tentando vender produto a cima do estoque.")
        else: 
            self.quantidade =- quantidade
            print(f'Foi realizado a venda de {quantidade} {self.nome}.')

    def calcular_total(self):
        self.vlr_total_estoque = self.preco * self.quantidade

        print("Preço total dos Produtos:", self.vlr_total_estoque)

coca = Produto('Coca-Cola', 12)
pepsi = Produto('Pepsi', 11)
fanta = Produto('Fanta', 11)

print('\n-----Tabela Coca-----\n')

coca.informacoes()
print('-----')
coca.estoque(10)
coca.informacoes()
print('-----')
coca.vendas(11)

print('\n-----Tabela Pepsi-----\n')

pepsi.informacoes()
print('-----')
pepsi.vendas(1)

print('\n-----Tabela Fanta-----\n')

fanta.informacoes()
fanta.estoque(10)
print('-----')
fanta.calcular_total()
print('-----')
fanta.vendas(6)

print('\n')
