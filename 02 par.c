// Incluindo as funções `printf` e `scanf`
#include <stdio.h>

int main() {
    int x;

    printf("Digite um numero inteiro: ");
    scanf("%d", &x);

    // Bloco condicional if...else
    // Lembrando que o operador % calcula o resto da divisão inteira
    if (x % 2 == 0) {
        printf("%d eh par.\n", x);
    } else {
        printf("%d eh impar.\n", x);
    }

    return 0;
}
