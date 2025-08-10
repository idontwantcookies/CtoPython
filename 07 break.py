# Código simples para ilustrar o uso do `break`, que é idêntico ao de C.

contador = 1

while True:
    contador *= 2

    if contador > 100:
        break


print(f"O contador esta em: {contador}")
