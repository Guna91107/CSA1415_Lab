#include <stdio.h>
#include <string.h>

int main()
{
    char exp[20];

    printf("Enter Expression: ");
    scanf("%s", exp);

    if (strlen(exp) == 3)
    {
        printf("\nTarget Code:\n");
        printf("MOV R0,%c\n", exp[0]);

        switch(exp[1])
        {
            case '+':
                printf("ADD R0,%c\n", exp[2]);
                break;

            case '-':
                printf("SUB R0,%c\n", exp[2]);
                break;

            case '*':
                printf("MUL R0,%c\n", exp[2]);
                break;

            case '/':
                printf("DIV R0,%c\n", exp[2]);
                break;
        }
    }
    else if (strlen(exp) == 5)
    {
        printf("\nTarget Code:\n");

        printf("MOV R0,%c\n", exp[2]);

        switch(exp[3])
        {
            case '+':
                printf("ADD R0,%c\n", exp[4]);
                break;

            case '-':
                printf("SUB R0,%c\n", exp[4]);
                break;

            case '*':
                printf("MUL R0,%c\n", exp[4]);
                break;

            case '/':
                printf("DIV R0,%c\n", exp[4]);
                break;
        }

        printf("MOV R1,%c\n", exp[0]);

        switch(exp[1])
        {
            case '+':
                printf("ADD R1,R0\n");
                break;

            case '-':
                printf("SUB R1,R0\n");
                break;

            case '*':
                printf("MUL R1,R0\n");
                break;

            case '/':
                printf("DIV R1,R0\n");
                break;
        }
    }
    else
    {
        printf("Expression not supported.");
    }

    return 0;
}