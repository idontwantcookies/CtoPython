# Programa que checa se um número inserido pelo usuário é par e imprime a
# resposta no terminal.

x = input("Digite um numero inteiro: ")

# Não podemos esquecer de fazer o type casting para inteiro!

x = int(x)

# Condicional em python dispensa o uso de parêntesis e de chaves. No entanto,
# a indentação é *obrigatória*! Não é mais só uma questão estética.
# A maioria dos códigos usa quatro espaços como indentação. Um bom editor de
# texto criará os 4 espaços automaticamente quando você apertar a tecla TAB.
# Tome cuidado: se você usar 4 espaços de indentação em uma parte do código,
# e depois usar 3 espaços, ou 2, ou TAB (quando o editor de texto não converte 
# automaticamente), ou qualquer número diferente de 4, o programa não irá rodar
# (erro de sintaxe).

# O fim da indentação indica o término do bloco.


if x % 2 == 0:
    # Os dois pontos indicam o início do bloco interno do `if`.
    print(f"{x} eh par.")

else:
    # Note que o `else` tem exatamente a mesma indentação do `if`.
    print(f"{x} eh impar.")
