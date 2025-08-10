N = input()
N = int(N)

i = 1

# Booleanos em Python (e na maioria das outras linguagens) têm um nome especial
# do tipo True ou False. Eles são equivalentes a 1 e 0, respectivamente, mas é
# mais semântico escrevê-los dessa forma.

# Operações lógicas em python são ligeiramente diferentes:
# `and` (Python) equivale a `&&` (C)
# `or` (Python) equivale a `||` (C)
# `not` (Python) equivale a `!` (C)

while i <= N:

    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz", end="")
    elif i % 3 == 0 and i % 5 != 0:
        print("Fizz", end="")
    elif (i % 3 != 0 and i % 5 == 0):
        print("Buzz", end="")
    else:
        print(i, end="")

    print(" ", end="")

    i = i + 1

print()
