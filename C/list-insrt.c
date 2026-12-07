#include <stdio.h>
struct node
{
    int data;
    struct node *next;
};
int main()
{
    int n, i, data;
    struct node *head = NULL;
    struct node *temp = NULL;
    printf("Enter how many numbers you want to insert: ");
    scanf("%d", &n);
    for (i = 0; i < n; i++)
    {
        printf("Enter the number %d: ", i + 1);
        scanf("%d", &data);
        struct node *new = (struct node *)malloc(sizeof(struct node));
        new->data = data;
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
    printf("New linked list is : ");
    struct node *current = head;
    while (current != NULL)
    {
        printf("%d ", current->data);
        current = current->next;
    }
    printf("\n Enter the new item u wnt to insert: ");
    scanf("%d", &data);
    /*
    if (head == NULL)
    {
        head->data = data;
        head->next = NULL;
    }
    else
    {
        struct node *new = (struct node *)malloc(sizeof(struct node));
        new->data = data;
        new->next = head;
        head = new;
    }
    */
    struct node *new = (struct node *)malloc(sizeof(struct node));
    new->data = data;
    new->next = NULL;
    if (head == NULL)
    {
        head = new;
    }
    else
    {
        temp = head;
        while (temp->next != NULL)
        {
            temp = temp->next;
        }
        temp->next = new;
    }
    printf("after insertion: ");
    current = head;
    while (current != NULL)
    {
        printf("%d ", current->data);
        current = current->next;
    }
}