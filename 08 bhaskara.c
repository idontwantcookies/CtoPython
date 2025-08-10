#include <stdio.h>
#include <math.h>

int main() {
    float a, b, c;
    float delta, x1, x2;

    printf("Insira o coeficiente a:");
    scanf("%f", &a);
    printf("Insira o coeficiente b:");
    scanf("%f", &b);
    printf("Insira o coeficiente c:");
    scanf("%f", &c);

    delta = b * b - 4 * a * c;

    if (delta < 0) {
        printf("Erro: a equacao nao possui solucao real.\n");
    } else if (delta == 0) {
        x1 = -b / (2 * a);
        printf("A equacao possui uma unica solucao: %.2f\n", x1);
    } else {
        x1 = (-b + sqrt(delta)) / (2 * a);
        x2 = (-b - sqrt(delta)) / (2 * a);
        printf("As solucoes sao %.2f e %.2f.\n", x1, x2);
    }
}
