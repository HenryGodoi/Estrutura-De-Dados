def soma_impares(n):
    if n < 1:
        return 0
    
    if n % 2 != 0:
        return n + soma_impares(n - 1)
    else:
        return soma_impares(n - 1)

soma = soma_impares(9)
print(f'Soma: {soma}')
