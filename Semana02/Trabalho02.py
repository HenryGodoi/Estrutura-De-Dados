
class ContaBancaria():
    def __init__(self, nome, numero, saldo):
        self.nome = nome
        self.numero = numero
        self.saldo = saldo

    def consultar_saldo(self):
        print(f"O saldo da conta do id {self.numero} é: {self.saldo}")

    def deposito(self, dep):
        if dep > 0:
            self.saldo += dep
            print(f"O valor: R$ {dep}, foi depositado com sucesso.")
        else:
            print("Erro!")

    def saque(self, saque):
        if saque > 0:
            self.saldo -= saque
            print(f"O valor: R$ {saque}, foi retirado com sucesso.")
        else:
            print("Erro!")

    def transferir(self, conta, valor):
        if valor > 0:
            conta.saldo += valor
            print("Tranferencia feita com sucesso.")

conta1 = ContaBancaria('Puntel', 1, 100)
conta2 = ContaBancaria('Eu', 2, 50)

conta1.transferir('conta2', 50)
conta2.consultar_saldo()
