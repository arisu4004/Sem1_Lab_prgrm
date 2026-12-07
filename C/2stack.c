#include <stdio.h>

#define SIZE 10

int main()
{
    int arr[SIZE];
    int top1 = -1;
    int top2 = SIZE;
    int choice, val, i;

    while (1)
    {
        printf("\nEnter ur choice\n");
        printf("1. Push to Stack 1\n2. Push to Stack 2\n");
        printf("3. Pop from Stack 1\n4. Pop from Stack 2\n");
        printf("5. Display Stacks\n");
        printf("6. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch (choice)
        {
        case 1:
            if (top1 + 1 == top2)
            {
                printf("Overflow! Stack is full.\n");
            }
            else
            {
                printf("Enter value to push to Stack 1: ");
                scanf("%d", &val);
                arr[++top1] = val;
                printf("Pushed %d to Stack 1.\n", val);
            }
            break;

        case 2:
            if (top2 - 1 == top1)
            {
                printf("Overflow! Stack is full.\n");
            }
            else
            {
                printf("Enter value to push to Stack 2: ");
                scanf("%d", &val);
                arr[--top2] = val;
                printf("Pushed %d to Stack 2.\n", val);
            }
            break;

        case 3:
            if (top1 == -1)
            {
                printf("Underflow! Stack 1 is empty.\n");
            }
            else
            {
                printf("Popped %d from Stack 1.\n", arr[top1--]);
            }
            break;

        case 4:
            if (top2 == SIZE)
            {
                printf("Underflow! Stack 2 is empty.\n");
            }
            else
            {
                printf("Popped %d from Stack 2.\n", arr[top2++]);
            }
            break;

        case 5:
            printf("\nStack 1 ");
            if (top1 == -1)
            {
                printf("Empty");
            }
            else
            {
                for (i = 0; i <= top1; i++)
                {
                    printf("%d ", arr[i]);
                }
            }

            printf("\nStack 2 ");
            if (top2 == SIZE)
            {
                printf("Empty");
            }
            else
            {
                for (i = SIZE - 1; i >= top2; i--)
                {
                    printf("%d ", arr[i]);
                }
            }
            printf("\n");
            break;

        case 6:
            return 0;

        default:
            printf("Invalid choice! Please try again.\n");
        }
    }
}