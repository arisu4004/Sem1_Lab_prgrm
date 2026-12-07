#include <stdio.h>
#define INF 9999
int main()
{
    int i, j, k, v;
    int dist[10][10];
    printf("Enter the matrix size: ");
    scanf("%d", &v);
    for (i = 0; i < v; i++)
    {
        for (j = 0; j < v; j++)
        {
            printf("Enter the weight of a%d%d: ", i + 1, j + 1);
            scanf("%d", &dist[i][j]);
        }
    }
    for (k = 0; k < v; k++)
    {
        for (i = 0; i < v; i++)
            for (j = 0; j < v; j++)
                if (dist[i][k] != INF && dist[k][j] != INF && dist[i][j] > dist[i][k] + dist[k][j])
                    dist[i][j] = dist[i][k] + dist[k][j];
    }
    printf("Matrix is : \n");
    for (i = 0; i < v; i++)
    {
        for (j = 0; j < v; j++)
        {
            if (dist[i][j] == 9999)
                printf("%7s", "INF");
            else
                printf("%7d", dist[i][j]);
        }
        printf("\n");
    }

    return 0;
}
/*
sample ip: 
 0,   5, INF
INF,   0,   3
2, INF,   0
sample op:
0,   5,   8
5,   0,   3
2,   7,   0
*/