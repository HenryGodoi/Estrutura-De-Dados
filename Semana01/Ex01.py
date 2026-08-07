
class Produto:
    def __init__(self, nome, preco_unitario, quantidade):
        self.nome = nome
        self.preco = preco_unitario
        self.quantidade = quantidade

    def calcular_total(self):
        self.vlr_total_estoque = self.preco * self.quantidade

        print("Preço total dos Produtos:", self.vlr_total_estoque)

    def mostrar_produto(self):
            print()
            print("Nome:", self.nome)
            print("Preço Unitário:", self.preco)
            print("Quantidade no Estoque:", self.quantidade)

            self.calcular_total()

Coca = Produto('Coca-Cola', 11, 9)
Coca.mostrar_produto()

Pepsi = Produto('Pepsi', 11, 10)
Pepsi.mostrar_produto()
