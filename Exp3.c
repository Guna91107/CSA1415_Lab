#include <stdio.h>
#include <ctype.h>

int main() {
    char ch;

    printf("Enter text (Ctrl+D/Ctrl+Z to stop):\n");

    while((ch=getchar())!=EOF){

        if(ch==' '||ch=='\t'||ch=='\n')
            continue;

        if(isalpha(ch))
            printf("%c -> Identifier\n",ch);

        else if(isdigit(ch))
            printf("%c -> Constant\n",ch);

        else if(ch=='+'||ch=='-'||ch=='*'||ch=='/')
            printf("%c -> Operator\n",ch);
    }

    return 0;
}