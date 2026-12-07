#include <stdio.h>
int main()
{
    int low, high, mid, n, item, flag = 0, a[10], i;
    printf("Enter how many numbers you want to insert: ");
    scanf("%d", &n);
    for (i = 0; i < n; i++)
    {
        printf("Enter the item a[%d]: ", i + 1);
        scanf("%d", &a[i]);
    }
    printf("Enter the number you want to search: ");
    scanf("%d", &item);
    low = 0;
    high = n - 1;
    while (low <= high)
    {
        mid = (low + high) / 2;
        if (a[mid] == item)
        {
            printf("Item found at %d", mid + 1);
            flag = 1;
            break;
        }
        else if (a[mid] < item)
            low = mid + 1;
        else
            high = mid - 1;
    }
    if (!flag)
    {
        printf("Item not found");
    }
}