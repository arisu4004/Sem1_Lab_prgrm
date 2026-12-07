#include <stdio.h>
int main()
{
    int n, rem, rev = 0, temp;
    printf("Enter the number: ");
    scanf("%d", &n);
    temp = n;
    while (n > 0)
    {
        rem = n % 10;
        rev = rev * 10 + rem;
        n /= 10;
    }
    printf("The reverse of %d is %d\n", temp, rev);
    if (rev == temp)
        printf("It's a pallindrome");
    else
        printf("It's not a pallindrome");
}