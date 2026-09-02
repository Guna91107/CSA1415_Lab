%{
#include <stdio.h>
#include <string.h>
char longest[100]; int max=0;
%}
%%
[a-zA-Z]+ {if(yyleng>max){max=yyleng;strcpy(longest,yytext);}}
[ \t\n]+ ;
. ;
%%
int yywrap(){return 1;}
int main(){
    printf("Enter a sentence:\n"); yylex();
    printf("Longest word = %s\nLength = %d\n",longest,max);
    return 0;
}
