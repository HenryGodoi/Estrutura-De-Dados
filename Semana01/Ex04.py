
class Livro:
    def __init__(self, titulo, autor, pag):
        self.titulo = titulo
        self.autor = autor
        self.pag = pag

    def curto_longo(self):
        if self.pag <= 100:
            print('Curto')
        else:
            print('Longo')

    def mostrar_resultado(self):
        print('Título:', self.titulo)
        print('Autor:', self.autor)
        print('Páginas:', self.pag)
        print('Definição:'), self.curto_longo()

Puntel = Livro('Estrutura de Dados', 'Puntel', 120)
Puntel.mostrar_resultado()

Cassol = Livro('Fundamentos', 'Cassol', 90)
Cassol.mostrar_resultado()
