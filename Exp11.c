#include <stdio.h>
#include <string.h>
struct Symbol
{
    char name[20];
    char datatype[20];
};
struct Symbol table[100];
int count = 0;
void insert()
{
    printf("Enter Symbol Name: ");
    scanf("%s", table[count].name);
    printf("Enter Data Type: ");
    scanf("%s", table[count].datatype);
    count++;
    printf("Symbol Inserted Successfully.\n");
}
void display()
{
    int i;
    if (count == 0)
    {
        printf("Symbol Table is Empty.\n");
        return;
    }
    printf("\n-------------------------\n");
    printf("Name\t\tDatatype\n");
    printf("-------------------------\n");

    for(i = 0; i < count; i++)
    {
        printf("%s\t\t%s\n", table[i].name, table[i].datatype);
    }
}
void search()
{
    char name[20];
    int i;
    printf("Enter Symbol Name to Search: ");
    scanf("%s", name);
    for(i = 0; i < count; i++)
    {
        if(strcmp(name, table[i].name) == 0)
        {
            printf("Symbol Found\n");
            printf("Name : %s\n", table[i].name);
            printf("Datatype : %s\n", table[i].datatype);
            return;
        }
    }
    printf("Symbol Not Found.\n");
}

int main()
{
    int choice;
    while(1)
    {
        printf("\n1.Insert\n2.Display\n3.Search\n4.Exit\n");
        printf("Enter Choice: ");
        scanf("%d", &choice);
        switch(choice)
        {
            case 1:
                insert();
                break;
            case 2:
                display();
                break;
            case 3:
                search();
                break;
            case 4:
                return 0;
            default:
                printf("Invalid Choice\n");
        }
    }
}