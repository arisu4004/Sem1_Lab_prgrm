#include <stdio.h>
int main()
{
    int b, dec = 0, temp, base = 1, rem;
    printf("Enter the binary number you want to convert: ");
    scanf("%d", &b);
    temp = b;
    while (b > 0)
    {
        rem = b % 10;
        dec += rem * base;
        base *= 2;
        b /= 10;
    }
    printf("Decimal of %d= %d", temp, dec);
}