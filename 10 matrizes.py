A = [
    [1, 2, 3],
    [4, 5, 6]
]

B = [
    [-1, 0, 2],
    [1, -2, -3]
]

soma = [
    [0, 0, 0],
    [0, 0, 0]
]

# Somando os elementos da matriz
for i in range(2):
    
    # Loop externo (linhas)

    for j in range(3):

        # Loop interno (colunas)

        soma[i][j] = A[i][j] + B[i][j]


for i in range(2):
    for j in range(3):
        # Para acessar o elemento ij da matriz A, fazemos o mesmo que em C:
        # chamamos `A[i][j]`. Aqui, cabe acrescentar que não precisamos passar
        # uma string para a função `print`; podemos simplesmente passar o número
        # que queremos imprimir.

        print(soma[i][j], end=" ")

        # Passamos o parâmetro `end=" "` para indicar para a função print que
        # NÃO queremos que ela termine com uma quebra de linha. Ao invés disso,
        # queremos que ela termine com um espaço entre cada número da mesma
        # linha.
    # Aqui, voltamos ao escopo do loop externo (note a indentação!).
    # Queremos imprimir uma quebra de linha agora.
    print()
