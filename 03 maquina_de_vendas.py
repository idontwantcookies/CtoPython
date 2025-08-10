print("1 - Agua")
print("2 - Suco")
print("3 - Refrigerante")
item = input("Escolha um item:")

item = int(item)

# Não há muita coisa interessante aqui. A regra da indentação continua valendo.
# Ao invés de `else if`, como em C, Python usa `elif`.

if item == 1:
    print("Voce escolheu agua. Valor: R$2,00")
elif item == 2:
    print("Voce escolheu suco. Valor: R$ 3,50")
elif item == 3:
    print("Voce escolheu refrigerante. Valor: 4,80")
else:
    print("Voce nao escolheu uma opcao valida.")
