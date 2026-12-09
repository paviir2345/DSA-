class Node:
    pass

def deleteNth(head, n):
    current = head
    count = 0

    # Count the nodes
    while current != None:
        count = count + 1
        current = current.next

    # Find the node to delete
    position = count - n

    current = head
    i = 0

    while i < position:
        current = current.next
        i = i + 1

    # Delete the node
    if current.prev != None:
        current.prev.next = current.next
    else:
        head = current.next

    if current.next != None:
        current.next.prev = current.prev

    return head


# Input: [1,2,3,4,5], n = 2

a = Node()
b = Node()
c = Node()
d = Node()
e = Node()

a.val = 1
b.val = 2
c.val = 3
d.val = 4
e.val = 5

a.prev = None
a.next = b

b.prev = a
b.next = c

c.prev = b
c.next = d

d.prev = c
d.next = e

e.prev = d
e.next = None

head = deleteNth(a, 2)

# Print the remaining list
while head != None:
    print(head.val, end=" ")
    head = head.next