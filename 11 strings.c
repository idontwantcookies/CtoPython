#include <stdio.h>
#include <string.h>

int main() {
    char nome1[] = "Ana Catarina";
    char nome2[] = "Lara";
    int cmp;
    int tamanho;

    cmp = strcmp(nome1, nome2);
    if (cmp == 0) {
        printf("O primeiro nome eh igual ao segundo.\n");
    } else if (cmp < 0) {
        printf("%s vem antes de %s na ordem lexicografica.\n", nome1, nome2);
    } else {
        printf("%s vem depois de %s na ordem lexicografica.\n", nome1, nome2);
    }

    tamanho = strlen(nome1);
    printf("%s tem %d caracteres.\n", nome1, tamanho);

    return 0;
}
