#include <STDIO.H>
int main()
{
    int arr[10], n, i;
    printf("Enter how many numbers you would like to insert: ");
    scanf("%d", &n);
    for (i = 0; i < n; i++)
    {
        printf("Please enter the element %d: ", i + 1);
        scanf("%d", &arr[i]);
    }
    printf("Original one is : ");
    for (i = 0; i < n; i++)
        printf("%d ", arr[i]);
    printf("\nReversed order is: ");
    for (i = n - 1; i >= 0; i--)
        printf("%d ", arr[i]);
}