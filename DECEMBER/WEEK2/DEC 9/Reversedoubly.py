class Node:
    pass

def reverse(head):
    current = head

    while current != None:
        temp = current.prev
        current.prev = current.next
        current.next = temp

        head = current
        current = current.prev

    return head


# Input: 1 <-> 2 <-> 3 <-> 4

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

head = reverse(a)

# Print reversed list
while head != None:
    print(head.val, end=" ")
    head = head.next