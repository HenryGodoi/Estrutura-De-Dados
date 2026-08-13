
class Aluno():
    def __init__(self, nome):
        self.nome = nome
        self.notas = []
    
    def adicionar_nota(self, nota):
        self.notas.append(nota)
    
    def calcular_media(self):
        if not self.notas:
            return 0.0
        
        soma = 0
        for nota in self.notas:
            soma += nota
        
        return soma / len(self.notas)
    
    def verificar_aprovacao(self):
        if self.calcular_media() >= 7:
            return 'Aprovado'
        return 'Reprovado'
    
aluno1 = Aluno('Kaetana')

aluno1.adicionar_nota(7)
aluno1.adicionar_nota(6)
aluno1.adicionar_nota(8)

print(f'Nome: {aluno1.nome}, Situação: {aluno1.verificar_aprovacao()}')

aluno2 = Aluno('Henry')

aluno1.adicionar_nota(7)
aluno1.adicionar_nota(6)
aluno1.adicionar_nota(4)

print(f'Nome: {aluno2.nome}, Situação: {aluno2.verificar_aprovacao()}')
