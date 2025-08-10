# Podemos usar infinito em python para simplificar nosso código.
# Importamos a variável `inf` da biblioteca (módulo) `math`.

from math import inf

print("Digite 5 numeros inteiros.")

# Ao invés de ler o primeiro valor e setar o maior igual a ele, podemos usar o
# recurso -inf. Isso significa que, ao lermos o primeiro valor de entrada do
# usuário, qualquer valor lido será maior que ele; portanto, ele será atualizado
# imediatamente. Isso reduz o número de linhas de código que vamos escrever.
# Essa técnica é muito usada em Estruturas de Dados e Algoritmos I e II.

maior = -inf


# A função `range`` cria uma sequência começando em 0, terminando em 4, e que
# cresce de 1 em 1. Então, o loop `for i in ...` faz com que a variável i
# itere sobre essa sequência.

for i in range(5):

    atual = input()
    atual = int(atual)

    if maior < atual:
        maior = atual

print("O maior dos 5 numeros digitados eh: %d\n", maior)


# A função range também pode ser chamada da seguinte maneira:
# range(3, 11, 2)
# Isso criaria uma sequência começando em 3, que cresce de 2 em 2, e continua
# enquanto o i-ésimo termo é menor que 11. Logo, a sequência criada seria
# 3, 5, 7, 9.

# Note que 11 não está incluso na sequência criada. Isso porque ela só é criada
# enquanto ela é < 11.

# Também podemos chamar a função `range` de forma decrescente:
# range(15, 3, -3)
# Que gera a sequência
# 15, 12, 9, 6.

# Note que o loop `for` de C é muito mais amplo do que o loop `for...in range`
# de python. Isso porque a função `range` só permite somar números inteiros,
# enquanto o loop `for` de C permite que o incremento seja escrito da forma como
# quisermos.

# No entanto, o loop `for` de Python é muito mais simples, e também permite que
# usemos outras funções além de `range`. Veremos mais à frente como fazer isso,
# além de outras vantagens dele.
