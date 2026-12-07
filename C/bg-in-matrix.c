#include <stdio.h>
int main()
{
    int rows, cols, big, mat[10][10], i, j;
    printf("Please enter the number of rows and columns you want: ");
    scanf("%d %d", &rows, &cols);
    for (i = 0; i < rows; i++)
        for (j = 0; j < cols; j++)
        {
            printf("Enter the element a[%d][%d]: ", i + 1, j + 1);
            scanf("%d", &mat[i][j]);
        }
    big = mat[0][0];
    for (i = 0; i < rows; i++)
        for (j = 0; j < cols; j++)
            if (mat[i][j] > big) 
                big = mat[i][j];
    printf("Matrix is : \n");
    for (i = 0; i < rows; i++)
    {
        for (j = 0; j < cols; j++)
        {
            printf("%d ", mat[i][j]);
        }
        printf("\n");
    }
    printf("\nBiggest number is %d", big);
    return 0;
}
