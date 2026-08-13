
class Funcionario:
    
    def __init__(self, nome, salario, cargo):
        self.nome = nome
        self.salario = salario
        self.cargo = cargo
        
    def calcular_bonus(self):
            
        if self.cargo == "Gerente":
            return self.salario * 1.10
        return self.salario * 1.05
    
f1 = Funcionario('Lazaro', 20000, 'Gerente')
f2 = Funcionario('Kaetana', 900, 'Aprendiz')

print(f'Nome: {f1.nome}, Salário {f1.calcular_bonus()}, Cargo: {f1.cargo}')  
print(f'Nome: {f2.nome}, Salário {f2.calcular_bonus()}, Cargo: {f2.cargo}')  
