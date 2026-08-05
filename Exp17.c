#include <stdio.h>
#include <string.h>
#include <ctype.h>

char prod[20][20];
char lead[26][20];
int visited[26];
int n;

void addChar(char set[], char ch)
{
    int i;
    for(i=0; set[i]!='\0'; i++)
        if(set[i]==ch)
            return;

    set[i]=ch;
    set[i+1]='\0';
}

void findLeading(char ch)
{
    int i,j;

    if(visited[ch-'A'])
        return;

    visited[ch-'A']=1;

    for(i=0;i<n;i++)
    {
        if(prod[i][0]==ch)
        {
            char *rhs=&prod[i][2];

            if(islower(rhs[0]) || rhs[0]=='(' || rhs[0]==')' ||
               rhs[0]=='+' || rhs[0]=='-' ||
               rhs[0]=='*' || rhs[0]=='/')
            {
                addChar(lead[ch-'A'],rhs[0]);
            }
            else if(isupper(rhs[0]))
            {
                findLeading(rhs[0]);

                for(j=0;lead[rhs[0]-'A'][j]!='\0';j++)
                    addChar(lead[ch-'A'],lead[rhs[0]-'A'][j]);

                if(rhs[1]!='\0' && !isupper(rhs[1]))
                    addChar(lead[ch-'A'],rhs[1]);
            }
        }
    }
}

int main()
{
    int i,j;

    printf("Enter number of productions: ");
    scanf("%d",&n);

    printf("Enter productions (Example: E=E+T)\n");

    for(i=0;i<n;i++)
        scanf("%s",prod[i]);

    for(i=0;i<26;i++)
    {
        lead[i][0]='\0';
        visited[i]=0;
    }

    for(i=0;i<n;i++)
        findLeading(prod[i][0]);

    printf("\nLEADING Sets\n");

    for(i=0;i<26;i++)
    {
        if(lead[i][0]!='\0')
        {
            printf("LEADING(%c) = { ",'A'+i);

            for(j=0;lead[i][j]!='\0';j++)
                printf("%c ",lead[i][j]);

            printf("}\n");
        }
    }

    return 0;
}