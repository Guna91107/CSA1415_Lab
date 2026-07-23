#include <stdio.h>
#include <string.h>

int main()
{
    char p[50], common[20], s1[20], s2[20];
    int i = 3, j = 0, k = 0, l = 0;
    char nt;

    printf("Enter production: ");
    scanf("%s", p);

    nt = p[0];

    while (p[i] != '|' && p[i] == p[i + j + 1])
    {
        common[j] = p[i];
        j++;
    }
    common[j] = '\0';

    i = 3 + j;
    while (p[i] != '|')
        s1[k++] = p[i++];
    s1[k] = '\0';

    i++;
    i = i + j;
    while (p[i] != '\0')
        s2[l++] = p[i++];
    s2[l] = '\0';

    printf("%c->%s%c'\n", nt, common, nt);
    printf("%c'->%s|%s\n", nt, s1, s2);

    return 0;
}