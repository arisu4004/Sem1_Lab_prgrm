#include <stdio.h>
int main()
{
    int sum;
    int a, b, c, d, e, f;
    printf("Enter the magic sum: ");
    scanf("%d", &sum);
    for (a = 1; a <= 9; a++)
        for (b = 1; b <= 9; b++)
            for (c = 1; c <= 9; c++)
                for (d = 1; d <= 9; d++)
                    for (e = 1; e <= 9; e++)
                        for (f = 1; f <= 9; f++)
                        {
                            if (a == b || a == c || a == d || a == e || a == f ||
                                b == c || b == d || b == e || b == f ||
                                c == d || c == e || c == f ||
                                d == e || d == f || e == f)
                                continue;
                            if (a + b + d == sum &&
                                a + c + f == sum &&
                                d + e + f == sum)
                            {
                                printf("\nMagic Triangle:\n\n");

                                printf(" %d\n", a);
                                printf(" / \\\n");
                                printf(" %d %d\n", b, c);
                                printf(" / \\\n");
                                printf(" %d---%d---%d\n", d, e, f);

                                return 0;
                            }
                        }

    printf("\nNo magic triangle possible for sum = %d\n", sum);

    return 0;
}