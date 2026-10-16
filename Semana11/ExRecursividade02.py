def contagem_regressiva(n):
    if n < 0:
        return
    if n % 2 == 0:
        print(n)
    contagem_regressiva(n - 1)

contagem_regressiva(8)
