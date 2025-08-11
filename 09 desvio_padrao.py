from math import sqrt

# Não existem vetores em Python. No lugar deles, temos listas.
# Quando criamos uma lista em Python, em geral, não inicializamos seus valores
# imediatamente. Ao invés disso, a criamos vazia, e depois vamos acrescentando
# valores a ela. Note que isso é impossível em C: vetores têm tamanho fixo.
# Listas em C são estudadas em Estruturas de Dados (3o período).

valores = []

media = 0

print("Insira 5 valores para calcular a media e o desvio padrao:")

for i in range(5):
    x = input()
    x = float(x)

    # Inclui o número x ao final da lista `valores`:
    valores.append(x)

    media += x

media = media / 5

variancia = 0

# O acesso aos elementos de uma lista é feito de forma idêntica à de C.

for i in range(5):
    variancia = variancia + (valores[i] - media) * (valores[i] - media)

variancia = variancia / 5

dp = sqrt(variancia)

print(f"A media eh {media:.2f} e o desvio padrao eh {dp:.2f}.")
