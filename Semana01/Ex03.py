
class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def atualizar_estoque(self, valor):
        self.quantidade += valor

    def mostrar_dados(self):
        print(f"Produto: {self.nome}")
        print(f'Preço: R${self.preco}')
        print(f'Estoque: {self.quantidade}')

coca = Produto('Coca-Cola', 11, 9)
pepsi = Produto('Pepsi', 11, 10)

print("Antes da atualização:")
coca.mostrar_dados()
coca.atualizar_estoque(5)
print()
pepsi.mostrar_dados()
pepsi.atualizar_estoque(15)

print()
print("Depois da atualização:")
print()
coca.mostrar_dados()
print()
pepsi.mostrar_dados()
