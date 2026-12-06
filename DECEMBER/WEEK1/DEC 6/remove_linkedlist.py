class Node:
    pass

def removeElements(head, val):

    while head != None and head.val == val:
        head = head.next

    current = head

    while current != None and current.next != None:
        if current.next.val == val:
            current.next = current.next.next
        else:
            current = current.next

    return head


# Create linked list: 1 -> 2 -> 6 -> 3 -> 4 -> 5 -> 6
a = Node()
b = Node()
c = Node()
d = Node()
e = Node()
f = Node()
g = Node()

a.val = 1
b.val = 2
c.val = 6
d.val = 3
e.val = 4
f.val = 5
g.val = 6

a.next = b
b.next = c
c.next = d
d.next = e
e.next = f
f.next = g
g.next = None

head = removeElements(a, 6)

while head != None:
    print(head.val, end=" ")
    head = head.next