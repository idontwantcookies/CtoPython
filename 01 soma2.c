// Para usar `printf` e `scanf`
#include <stdio.h>

int main() {
    // Declara as "gavetas" do tipo inteiro e lhes dá o nome `a`, `b` e `soma`.
    int a, b;   // Variáveis que serão somadas
    int soma;   // Resultado da soma

    printf("Digite o primeiro numero: ");
    scanf("%d", &a);    // Lê a entrada do usuário e armazena na variável `a`

    printf("Digite o segundo numero: ");
    scanf("%d", &b);    // Lê a entrada do usuário e armazena na variável `b`

    
    soma = a + b;       // Soma `a` e `b` e atribui o resultado a `soma`

    printf("A soma de a e b eh %d\n", soma);

    return 0;
}
