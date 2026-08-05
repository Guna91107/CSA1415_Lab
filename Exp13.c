#include <stdio.h>

char str[100];
int i = 0;
int error = 0;

void S()
{
    if(str[i] == 'a')
    {
        i++;

        if(str[i] == 'a')
        {
            S();
        }

        if(str[i] == 'b')
        {
            i++;
        }
        else
        {
            error = 1;
        }
    }
    else
    {
        error = 1;
    }
}

int main()
{
    printf("Enter String: ");
    scanf("%s", str);

    S();

    if(error == 0 && str[i] == '\0')
        printf("String Accepted\n");
    else
        printf("String Rejected\n");

    return 0;
}