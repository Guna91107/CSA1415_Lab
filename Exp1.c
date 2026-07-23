#include <stdio.h>
#include <ctype.h>

int main() {
    char str[100];
    int i;

    printf("Enter a line: ");
    scanf("%[^\n]", str);

    for(i = 0; str[i] != '\0'; i++) {
        if(str[i] == '/' && str[i+1] == '/')
            break;

        if(str[i] == ' ' || str[i] == '\t')
            continue;

        if(isalpha(str[i]))
            printf("%c is an Identifier\n", str[i]);

        else if(isdigit(str[i]))
            printf("%c is a Constant\n", str[i]);

        else if(str[i]=='+' || str[i]=='-' || str[i]=='*' || str[i]=='/' || str[i]=='=')
            printf("%c is an Operator\n", str[i]);

        else if(str[i]=='(' || str[i]==')' || str[i]=='{' || str[i]=='}')
            printf("%c is an Symbol\n", str[i]);
    }
    return 0;
}