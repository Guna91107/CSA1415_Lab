#include <stdio.h>
#include <string.h>
#include <ctype.h>

char prod[20][20];
char trail[26][20];
int visited[26];
int n;

void addChar(char set[], char ch)
{
    int i;

    for(i = 0; set[i] != '\0'; i++)
    {
        if(set[i] == ch)
            return;
    }

    set[i] = ch;
    set[i + 1] = '\0';
}

void findTrailing(char ch)
{
    int i, j;

    if(visited[ch - 'A'])
        return;

    visited[ch - 'A'] = 1;

    for(i = 0; i < n; i++)
    {
        if(prod[i][0] == ch)
        {
            int len = strlen(prod[i]);

            char last = prod[i][len - 1];
            char secondLast = prod[i][len - 2];

            if(islower(last) || strchr("+-*/()", last))
            {
                addChar(trail[ch - 'A'], last);
            }
            else if(isupper(last))
            {
                findTrailing(last);

                for(j = 0; trail[last - 'A'][j] != '\0'; j++)
                    addChar(trail[ch - 'A'], trail[last - 'A'][j]);

                if(!isupper(secondLast) && secondLast != '=')
                    addChar(trail[ch - 'A'], secondLast);
            }
        }
    }
}

int main()
{
    int i, j;

    printf("Enter number of productions: ");
    scanf("%d", &n);

    printf("Enter productions (Example: E=E+T)\n");

    for(i = 0; i < n; i++)
    {
        scanf("%s", prod[i]);
        trail[i][0] = '\0';
    }

    for(i = 0; i < 26; i++)
        visited[i] = 0;

    for(i = 0; i < n; i++)
        findTrailing(prod[i][0]);

    printf("\nTRAILING Sets\n");

    for(i = 0; i < 26; i++)
    {
        if(trail[i][0] != '\0')
        {
            printf("TRAILING(%c) = { ", i + 'A');

            for(j = 0; trail[i][j] != '\0'; j++)
                printf("%c ", trail[i][j]);

            printf("}\n");
        }
    }

    return 0;
}