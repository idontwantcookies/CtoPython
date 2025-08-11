# Código simples para ilustrar o uso do `break`, que é idêntico ao de C.

contador = 1

# Booleanos em Python (e na maioria das outras linguagens) têm um nome especial
# do tipo True ou False. Eles são equivalentes a 1 e 0, respectivamente, mas é
# mais semântico escrevê-los dessa forma.

# Operações lógicas em python são ligeiramente diferentes:
# `and` (Python) equivale a `&&` (C)
# `or` (Python) equivale a `||` (C)
# `not` (Python) equivale a `!` (C)

while True:
    contador *= 2

    if contador > 100:
        break


print(f"O contador esta em: {contador}")
