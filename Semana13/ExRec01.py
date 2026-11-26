def soma(n):
    if n == 1:
        return 1
    else:
        return n + soma(n - 1)
    
resultado = soma(6)

print(resultado)
