#include <stdio.h>
#include <ctype.h>

char input[100];
int i = 0;
int error = 0;

void E();
void EP();
void T();
void TP();
void F();

void E()
{
    T();
    EP();
}

void EP()
{
    if(input[i] == '+')
    {
        i++;
        T();
        EP();
    }
}

void T()
{
    F();
    TP();
}

void TP()
{
    if(input[i] == '*')
    {
        i++;
        F();
        TP();
    }
}

void F()
{
    if(isalpha(input[i]))
    {
        i++;
    }
    else if(input[i] == '(')
    {
        i++;
        E();

        if(input[i] == ')')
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
    printf("Enter Expression: ");
    scanf("%s", input);

    E();

    if(error == 0 && input[i] == '\0')
        printf("Valid Expression\n");
    else
        printf("Invalid Expression\n");

    return 0;
}