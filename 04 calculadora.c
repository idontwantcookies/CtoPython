#include <stdio.h>

int main() {
    int opcao;
    int a, b;

    printf("1 - Soma\n");
    printf("2 - Subtracao\n");
    printf("Escolha uma opcao:\n");

    scanf("%d", &opcao);

    printf("Digite o primeiro numero:");
    scanf("%d", &a);
    printf("Digite o segundo numero:");
    scanf("%d", &b);

    switch (opcao) {
        case 1:
            printf("A soma dos dois numeros eh %d.\n", a + b);
            break;
        case 2:
            printf("A diferenca entre os dois numeros eh %d\n", a - b);
            break;
        default:
            printf("Opcao invalida.\n");
            break;
        }

    return 0;
}
