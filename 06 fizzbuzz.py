N = input()
N = int(N)

i = 1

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
