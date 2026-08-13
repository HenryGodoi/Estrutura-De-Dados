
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
    
aluno1 = Aluno('Kaetana')

aluno1.adicionar_nota(7)
aluno1.adicionar_nota(6)
aluno1.adicionar_nota(8)

aluno2 = Aluno('Henry')

aluno2.adicionar_nota(7)
aluno2.adicionar_nota(7)
aluno2.adicionar_nota(6)

aluno3 = Aluno('Luiz')

aluno3.adicionar_nota(0)
aluno3.adicionar_nota(6)
aluno3.adicionar_nota(7)

turma = []
turma.append(aluno1)
turma.append(aluno2)
turma.append(aluno3)

for aluno in turma:
    print(f'Nome: {aluno.nome}, Média: {aluno.calcular_media():.1f}')
