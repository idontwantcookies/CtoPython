#include <stdio.h>
#include <math.h>

int main() {
    float valores[5];
    float media = 0;
    float variancia = 0;
    float dp;

    printf("Insira 5 valores para calcular a media e o desvio padrao: ");
    for (int i = 0; i < 5; i++) {
        scanf("%f", &valores[i]);
        media += valores[i];
    }
    media = media / 5;

    for (int i = 0; i < 5; i++) {
        variancia = variancia + (valores[i] - media) * (valores[i] - media);
    }
    variancia = variancia / 5;

    dp = sqrt(variancia);

    printf("A media eh %.2f e o desvio padrao eh %.2f.\n", media, dp);
}
