#include <stdio.h>
struct node
{
    int data;
    struct node *next;
};
int main()
{
    struct node *front = NULL;
    struct node *rear = NULL;
    int ch, val;
    while (1)
    {
        printf("\n1.Insert \n 2.Delete \n 3.Print \n 4.Exit\n");
        scanf("%d", &ch);
        if (ch == 1)
        {
            struct node *new = (struct node *)malloc(sizeof(struct node));
            printf("Enter the item you want to insert : ");
            scanf("%d", &val);
            new->data = val;
            if (front == NULL)
            {
                front = rear = new;
                rear->next = front;
            }
            else
            {
                rear->next = new;
                rear = new;
                rear->next = front;
            }
        }
        else if (ch == 2)
        {
            if (front == NULL)
            {
                printf("\nNo data available ");
                continue;
            }
            else if (front == rear)
            {
                printf("\nDeleted %d\n ", front->data);
                free(front);
                front = rear = NULL;
            }
            else
            {
                struct node *temp = front;
                printf("\nDeleted %d \n", temp->data);
                front = front->next;
                rear->next = front;
                free(temp);
            }
        }
        else if (ch == 3)
        {
            if (front == NULL)
                printf("\nQ is empty\n");
            else
            {
                struct node *temp = front;
                printf("Q elements is :\n ");
                do
                {
                    printf("%d ", temp->data);
                    temp = temp->next;
                } while (temp != front);
                printf("\n");
            }
        }
        else
            break;
    }
    return 0;
}