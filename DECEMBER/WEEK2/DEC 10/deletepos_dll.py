class Node:
    pass

def delete(head, position):
    current = head

    if position == 0:
        head = head.next

        if head != None:
            head.prev = None

        return head

    i = 0

    while i < position:
        current = current.next
        i = i + 1

    current.prev.next = current.next

    if current.next != None:
        current.next.prev = current.prev

    return head



a = Node()
b = Node()
c = Node()
d = Node()

a.val = 1
b.val = 2
c.val = 3
d.val = 4

a.prev = None
a.next = b

b.prev = a
b.next = c

c.prev = b
c.next = d

d.prev = c
d.next = None

head = delete(a, 2)

while head != None:
    print(head.val, end=" ")
    head = head.next