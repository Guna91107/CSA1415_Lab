#include <stdio.h>
#include <string.h>

int main()
{
    char exp[20];
    char op1, op2;
    int temp = 1;

    printf("Enter Expression: ");
    scanf("%s", exp);

    int len = strlen(exp);

    while (1)
    {
        int found = 0;

        for (int i = 0; i < len; i++)
        {
            if (exp[i] == '*' || exp[i] == '/')
            {
                op1 = exp[i - 1];
                op2 = exp[i + 1];

                printf("t%d = %c %c %c\n", temp, op1, exp[i], op2);

                exp[i - 1] = 't';
                exp[i] = temp + '0';
                strcpy(&exp[i + 1], &exp[i + 2]);

                len = strlen(exp);
                temp++;
                found = 1;
                break;
            }
        }
        if (found)
            continue;
        for (int i = 0; i < len; i++)
        {
            if (exp[i] == '+' || exp[i] == '-')
            {
                if (exp[i - 1] == 't')
                {
                    op1 = exp[i];
                }
                printf("t%d = %c %c %c\n", temp, exp[i - 1], exp[i], exp[i + 1]);

                exp[i - 1] = 't';
                exp[i] = temp + '0';
                strcpy(&exp[i + 1], &exp[i + 2]);

                len = strlen(exp);
                temp++;
                found = 1;
                break;
            }
        }
        if (!found)
            break;
    }

    return 0;
}