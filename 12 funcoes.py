from math import pi     # pi, com alta precisão decimal

# Não é preciso especificar o tipo de retorno de uma função em python,
# assim como não é preciso especificar o tipo dos parâmetros de entrada.

def area_retangulo(altura, largura):
    return altura * largura

def area_circulo(raio):
    return pi * raio * raio

# Embora não seja obrigatório, é comum explicitarmos a função `main` em Python
# da maneira abaixo. Isso facilita a separação do que é execução do script, e
# o que são funções do script.

if __name__ == "__main__":
    # O corpo da `main` fica aqui dentro.
    x = input("Insira a largura do retangulo:")
    y = input("Insira a altura do retangulo:")

    x = float(x)
    y = float(y)

    area = area_retangulo(x, y)

    print(f"O retangulo tem area igual a {area:.2f}.")

    r = input("Insira o raio do circulo:")
    
    r = float(r)

    area = area_circulo(r)

    print(f"A area do circulo eh {area:.2f}.")



# Outra maneira de "emular" a função `main` é assim:

# def main():
#     ...
#     (bloco de código)
#     ...

# if __name__ == "__main__":
#     main()


# Esse design pattern é um pouco mais limpo, pois deixa explícito que estamos
# tratando da função main, e não de um bloco de `if`.

# Por baixo dos panos, o que acontece é: `__name__` é uma variável que contém o
# nome do arquivo atual. No entanto, quando executamos o arquivo diretamente
# pelo terminal, usando, por exemplo, o comando `python 12-funcoes.py`, o
# interpretador do Python o renomea para "__main__", pois é o arquivo principal
# pelo qual o código está sendo inicializado.

# Quaisquer arquivos que sejam importados a partir dele terão seu próprio nome do
# arquivo, exceto pelo arquivo nomeado __main__. Isso permite que só executemos o
# script desse arquivo quando ele é executado diretamente do terminal, ao invés
# de ser importado por outro.

# Isso pode ser útil em projetos grandes onde se deseja reaproveitar as funções
# de um script específico sem rodá-lo por completo.
