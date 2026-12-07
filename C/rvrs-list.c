#include <stdio.h>
struct node
{
    int data;
    struct node *next;
};
int main()
{
    int n, i, val;
    struct node *head = NULL;
    printf("Enter how many numbers you want to insert : ");
    scanf("%d", &n);
    for (i = 0; i < n; i++)
    {
        printf("Enter the item %d: ", i + 1);
        scanf("%d", &val);
        struct node *new = (struct node *)malloc(sizeof(struct node));
        new->data = val;
        new->next = head;
        head = new;
    }
    printf("The reversed list is: ");
    struct node *current = head;
    while (current != NULL)
    {
        printf("%d ", current->data);
        current = current->next;
    }
}