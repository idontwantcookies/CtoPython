# Strings são inclusas por padrão em Python. Não é preciso importar nada.
# Além disso, não é necessário dizer o tamanho de uma string ao criá-la.

texto = "a cara rajada da jararaca" # string com 25 caracteres

# Acessamos a posição de uma string da mesma forma que acessamos um elemento
# de uma lista:

print(texto[5])

# Observação: não existe o tipo `char` em python. O elemento `texto[5]` é uma
# string de tamanho 1.
print("A sexta letra da string é:")
print(type(texto[5]))

# Por causa disso, aspas simples e aspas duplas significam a mesma coisa em Python.
print("A string abaixo foi criada usando aspas duplas:")
print('a base do teto desaba')

# Em Python, strings são IMUTÁVEIS. Isso significa que não é possível modificar
# um elemento de uma string depois que ela é criada. Experimente descomentar
# a linha abaixo e veja o erro que ocorre:
# print("Agora, tentaremos modificar um caractere da string.")
# texto[5] = "e"

# Observação: uma string não possui o caractere NULL TERMINATOR (\0) em Python.
# Ao invés disso, a string sabe seu próprio tamanho.
print("O tamanho da primeira string é:")
print(len(texto))

# As duas linhas abaixo funcionariam em C, mas não funcionam em Python:
# print("Tentando acessar")
# texto[25]
# (Experimente descomentá-las.)

# Agora, vamos comparar duas strings:
nome1 = "Ana Catarina"
nome2 = "Lara"

print()
print(nome1)
print(nome2)

# Equivalente ao strcmp, podemos simplesmente usar os operadores de comparação:
if nome1 == nome2:
    print("O primeiro nome eh igual ao segundo.")
elif nome1 < nome2:
    print(f"{nome1} vem antes de {nome2} na ordem lexicográfica.")
else:
    print(f"{nome1} vem depois de {nome2} na ordem lexicográfica.")

tamanho = len(nome1)
print(f"{nome1} tem {tamanho} caracteres.")
