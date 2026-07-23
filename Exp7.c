#include <stdio.h>

int main()
{
    char p[10][20], first[20];
    int n, i, j, k = 0;
    char ch;

    printf("Enter number of productions: ");
    scanf("%d", &n);

    printf("Enter productions (Example: S=Aa):\n");
    for(i = 0; i < n; i++)
        scanf("%s", p[i]);

    printf("Enter non-terminal: ");
    scanf(" %c", &ch);

    for(i = 0; i < n; i++)
    {
        if(p[i][0] == ch)
        {
            if(p[i][2] >= 'A' && p[i][2] <= 'Z')
            {
                for(j = 0; j < n; j++)
                {
                    if(p[j][0] == p[i][2])
                    {
                        first[k++] = p[j][2];
                    }
                }
            }
            else
            {
                first[k++] = p[i][2];
            }
        }
    }

    printf("FIRST(%c) = { ", ch);
    for(i = 0; i < k; i++)
        printf("%c ", first[i]);
    printf("}");

    return 0;
}