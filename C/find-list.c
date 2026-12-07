#include <stdio.h>
struct node
{
    int data;
    struct node *next;
};
int main()
{
    struct node *head = NULL;
    struct node *temp = NULL;
    int i, n, val, item, flag = 0;
    printf("Enter how many numbers : ");
    scanf("%d", &n);
    for (i = 0; i < n; i++)
    {
        printf("Enter the item %d: ", i + 1);
        scanf("%d", &val);
        struct node *new = (struct node *)malloc(sizeof(struct node));
        new->data = val;
        new->next = NULL;
        if (head == NULL)
        {
            head = temp = new;
        }
        else
        {
            temp->next = new;
            temp = new;
        }
    }
    printf("Enter the item you want to search: ");
    scanf("%d", &item);
    struct node *current = (struct node *)malloc(sizeof(struct node));
    current = head;
    while (current != NULL)
    {
        if (current->data == item)
        {
            flag = 1;
            printf("Item found");
            break;
        }
        current = current->next;
    }
    if (!flag)
        printf("Item not found");
    return 0;
}