#include <stdio.h>
#include <string.h>

int main()
{
    char p[20], nt, alpha[20], beta[20];
    int i, j = 0, k = 0;

    printf("Enter production: ");
    scanf("%s", p);

    nt = p[0];

    if (p[3] == nt)
    {
        for (i = 4; p[i] != '|'; i++)
            alpha[j++] = p[i];
        alpha[j] = '\0';

        for (i = i + 1; p[i] != '\0'; i++)
            beta[k++] = p[i];
        beta[k] = '\0';

        printf("%c->%s%c'\n", nt, beta, nt);
        printf("%c'->%s%c'|e\n", nt, alpha, nt);
    }
    else
    {
        printf("No Left Recursion");
    }

    return 0;
}