#include <stdio.h>
int main()
{
    int x, count = 1, i, j;
    printf("Enter how many rows you want: ");
    scanf("%d", &x);
    for (i = 0; i < x; i++)
    {
        for (j = 0; j <= i; j++)
        {
            printf("%d ", count);
            count++;
        }

        printf("\n");
    }
}