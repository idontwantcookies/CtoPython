# Importando a função raiz quadrada (`sqrt`)
from math import sqrt

# Note que podemos importar só uma função de um módulo inteiro.
# Para checar tudo que um módulo oferece, use
# import math
# print(help(math))

# O equivalente ao `#include <math.h> em Python, tecnicamente, é`
# from math import *
# (Que significa: importe tudo do módulo `math`)
# No entanto, é fortemente recomendado importar apenas o que for usar.
# Se você, acidentalmente, usar variáveis ou funçõres próprias com o mesmo
# nome de alguma da biblioteca, o programa pode apresentar comportamento
# inesperado.

a = input("Insira o coeficiente a:")
b = input("Insira o coeficiente b:")
c = input("Insira o coeficiente c:")

# Type casting para float
a = float(a)
b = float(b)
c = float(c)

delta = b * b - 4 * a * c

if delta < 0:
    print("Erro: a equaaoo nao possui solucao real.")
elif delta == 0:
    x1 = -b / (2 * a)
    print(f"A equacao possui uma unica solucao: {x1:.2f}")
else:
    x1 = (-b + sqrt(delta)) / (2 * a)
    x2 = (-b - sqrt(delta)) / (2 * a)
    print(f"As solucoes são {x1:.2f} e {x2:.2f}")
