
def empilhar_caixa(n):
    if n < 1:
        return
    print(n)
    empilhar_caixa(n - 1)

n = int(input('Digite a quantidade de caixa: '))
empilhar_caixa(n)
