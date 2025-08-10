#include <stdio.h>

int main() {
    int N, i;

    scanf("%d", &N);

    i = 1;
    while (i <= N) {

        if (i % 3 == 0 && i % 5 == 0) {
            printf("FizzBuzz");
        } else if (i % 3 == 0 && i % 5 != 0) {
            printf("Fizz");
        } else if (i % 3 != 0 && i % 5 == 0) {
            printf("Buzz");
        } else {
            printf("%d", i);
        }
        printf(" ");

        i++;
    }
    printf("\n");

    return 0;
}
