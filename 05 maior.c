#include <stdio.h>

int main() {
    int maior, atual;

    printf("Digite 5 numeros inteiros.\n");

    scanf("%d", &maior);
    for (int i = 1; i < 5; i = i + 1) {
        scanf("%d", atual);
        if (maior < atual) {
            maior = atual;
        }
    }

    printf("O maior dos 5 numeros digitados eh: %d\n", maior);

    return 0;
}
