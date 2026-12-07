#include <stdio.h>
#include <stdlib.h>
int main()
{
    int *arr, size = 5, count = 0, i, *temp;
    char line[10];
    arr = (int *)malloc(size * sizeof(int));
    printf("enter the numbers one by one: ");
    if (arr == NULL)
    {
        printf("Initial memory allocation failed!\n");
        return 1;
    }
    while (1)
    {
        fgets(line, sizeof(line), stdin);
        if (line[0] == '\n')
            break;
        if (count >= size)
        {
            size += 5;
            temp = (int *)realloc(arr, size * sizeof(int));
            if (temp == NULL)
            {
                printf("Memory reallocation failed!\n");
                free(arr);
                return 1;
            }
            arr = temp;
        }
        arr[count] = atoi(line);
        count++;
    }
    printf("The numbers u entered:\n");
    for (i = 0; i < count; i++)
        printf("%d ", arr[i]);
    free(arr);
    return 0;
}