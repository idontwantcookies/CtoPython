#include <stdio.h>

int main() {
    int item;

    printf("1 - Agua\n");
    printf("2 - Suco\n");
    printf("3 - Refrigerante\n");
    printf("Escolha um item:\n");

    scanf("%d", &item);

    if (item == 1) {
        printf("Voce escolheu agua. Valor: R$2,00\n");
    } else if (item == 2) {
        printf("Voce escolheu suco. Valor: R$ 3,50\n");
    } else if (item == 3) {
        printf("Voce escolheu refrigerante. Valor: 4,80\n");
    } else {
        printf("Voce nao escolheu uma opcao valida.\n");
    }

    return 0;
}
