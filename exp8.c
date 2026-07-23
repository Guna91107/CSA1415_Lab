#include <stdio.h>

int main()
{
    char p[10][20], ch, follow[20];
    int n, i, j, k = 0;

    printf("Enter number of productions: ");
    scanf("%d", &n);

    printf("Enter productions:\n");
    for(i = 0; i < n; i++)
        scanf("%s", p[i]);

    printf("Enter non-terminal: ");
    scanf(" %c", &ch);

    if(ch == p[0][0])
        follow[k++] = '$';

    for(i = 0; i < n; i++)
    {
        for(j = 2; p[i][j] != '\0'; j++)
        {
            if(p[i][j] == ch)
            {
                if(p[i][j + 1] != '\0')
                    follow[k++] = p[i][j + 1];
            }
        }
    }

    printf("FOLLOW(%c) = { ", ch);
    for(i = 0; i < k; i++)
        printf("%c ", follow[i]);
    printf("}");

    return 0;
}