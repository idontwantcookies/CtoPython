#include <stdio.h>

int main() {
    int contador = 1;

    while (1) {
        contador *= 2;

        if (contador > 100) {
            break;
        }
    }

    printf("O contador esta em: %d\n", contador);

    return 0;
}
