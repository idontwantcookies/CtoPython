print("1 - Soma")
print("2 - Subtracao")
opcao = input("Escolha uma opcao:")

opcao = int(opcao)

a = input("Digite o primeiro numero:")
b = input("Digite o segundo numero:")

a = int(a)
b = int(b)

# O comando `match` é equivalente ao `switch` de C, mas só está disponível
# a partir do Python 3.10+. Versões antigas não possuíam equivalente ao `switch`.

match opcao:
    case 1:
        print(f"A soma dos dois numeros eh {a + b}.")
    case 2:
        print(f"A diferenca entre os dois numeros eh {a - b}.")
    case default:
        # O comando `match` do Python é um pouco diferente do `switch` de C.
        # É possível fazer casamento de padrões bastante elaborados e armazená-los
        # em uma variável, mas, para esse curso, basta saber que vamos armazenar
        # qualquer outra `opcao` na variável `default`. Ela pode ou não ser
        # usada no escopo abaixo. O nome da variável não precisa ser `default`.
        # É frequente usar o nome `_` (somente um underscore) quando não preten-
        # demos usar a variável criada.
        print("Opcao invalida.")
