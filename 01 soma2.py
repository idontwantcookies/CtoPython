# Em C, a função `scanf` retorna um inteiro indicando quantas variáveis foram
# lidas e armazenadas com sucesso a partir da entrada do usuário.
# Em Python, no entanto, o retorno da função `input` (equivalente a `scanf`)
# é uma string contendo a entrada do usuário. 

# A função `scanf` (C) lê uma entrada até o primeiro espaço em branco;
# por outro lado, a função `input` (Python) lê a _linha inteira_ e retorna
# uma string com tudo que foi lido naquela linha.

# Não é preciso declarar o tipo das variáveis a e b. Python possui tipagem
# dinâmica, o que significa que a variável "sabe" qual é seu próprio tipo,
# e que você pode mudar tanto o valor quanto o tipo de uma variável a qualquer
# momento.

# Por exemplo, a = 2 declara e inicializa uma variável do tipo inteiro, e a
# atribui o nome `a`.

a = input("Digite o primeiro numero: ")
b = input("Digite o segundo numero: ")

# Como a e b são automaticamente lidas como strings, precisamos convertê-las
# para inteiros. Para isso, usamos type casting de forma similar a C, mas
# aqui o type casting é feito pela função `int`.

# Experimente apagar as duas linhas abaixo para ver o que acontece :)

a = int(a)
b = int(b)

# Declara a variável `soma` e atribui a ela o valor `a + b`.
# Todos os operadores aritméticos de C (+,-,*,/,%) funcionam da mesma maneira
# em python. Isso também vale para os operadores de comparação (<, <=, >= >,
# ==, !=).

soma = a + b

# Imprime a saída.

print(f"A soma de a e b eh {soma}")
