class Node:
    pass

def removeDuplicates(head):
    current = head

    while current != None and current.next != None:
        if current.val == current.next.val:
            current.next = current.next.next
        else:
            current = current.next

    return head


# Create linked list: 1 -> 1 -> 2
a = Node()
b = Node()
c = Node()

a.val = 1
b.val = 1
c.val = 2

a.next = b
b.next = c
c.next = None

head = removeDuplicates(a)

while head != None:
    print(head.val, end=" ")
    head = head.next