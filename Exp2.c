#include <stdio.h>
#include <string.h>

int main() {
    char str[200];

    printf("Enter line: ");
    fgets(str, sizeof(str), stdin);

    if(strncmp(str,"//",2)==0)
        printf("Single Line Comment");
    else if(strncmp(str,"/*",2)==0)
        printf("Multi Line Comment");
    else
        printf("Not a Comment");

    return 0;
}