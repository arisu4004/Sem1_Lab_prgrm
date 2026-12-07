#include <stdio.h>
#include <math.h>
int lgth(int temp)
{
    int count = 0;
    while (temp > 0)
    {
        temp /= 10;
        count++;
    }
    return count;
}
int main()
{
    int rem, arm = 0, n, temp, l;
    printf("Enter the nuumber u want to check: ");
    scanf("%d", &n);
    temp = n;
    l = lgth(temp);
    while (n > 0)
    {
        rem = n % 10;
        arm += round(pow(rem, l));
        n /= 10;
    }
    // printf("The armstrong is %d == %d\n", temp, arm);
    (temp == arm) ? printf("It's an armstrong") : printf("It's not an armstrong number");
    return 0;
}