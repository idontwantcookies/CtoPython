#include <stdio.h>

float area_retangulo(float altura, float largura) {
    return altura * largura;
}

float area_circulo(float raio) {
    return 3.14 * raio;
}

int main() {
    float x, y, r;
    float area;

    printf("Insira a largura do retangulo:");
    scanf("%f", &x);
    printf("Insira a altura do retangulo:");
    scanf("%f", &y);

    area = area_retangulo(x, y);
    printf("A area do retangulo eh %.2f\n", area);

    printf("Insira o raio do circulo:");
    scanf("%f", &r);

    area = area_circulo(r);
    printf("A area do circulo eh %.2f\n", area);

    return 0;
}