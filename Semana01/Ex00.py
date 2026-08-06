
class Aluno:
    def __init__(self, nome, idade, endereco):
        self.nome = nome
        self.idade = idade
        self.endereco = endereco
        self.disciplina = 0
        self.situacao = True

    def alterar_disciplina(self, disciplina):
        self.disciplina = disciplina

    def mostrar_quantidade_disciplina(self):
        print("quantidade de disciplina:", self.disciplina)

    def alterar_situacao(self):
        if self.situacao == True:
            self.situacao = False
        else:
            self.situacao = True

    def mostrar_situacao(self):
        print()
        print("Nome:", self.nome)
        print("Situação:", self.situacao)
        self.mostrar_quantidade_disciplina()

luis = Aluno('Luis com S', 18, 'Recanto Maestro')
luis.mostrar_situacao()
luis.alterar_situacao()
luis.alterar_disciplina(10)
luis.mostrar_situacao()

luiz = Aluno("Luiz com Z", 18, "TecnoAMF")
luiz.mostrar_situacao()
