class Node:
    pass

def removeDuplicates(head):
    dummy = Node()
    dummy.next = head

    prev = dummy
    current = head

    while current != None:
        if current.next != None and current.val == current.next.val:
            value = current.val

            while current != None and current.val == value:
                current = current.next

            prev.next = current
        else:
            prev = current
            current = current.next

    return dummy.next


# Create linked list: 1 -> 2 -> 3 -> 3 -> 4 -> 4 -> 5
a = Node()
b = Node()
c = Node()
d = Node()
e = Node()
f = Node()
g = Node()

a.val = 1
b.val = 2
c.val = 3
d.val = 3
e.val = 4
f.val = 4
g.val = 5

a.next = b
b.next = c
c.next = d
d.next = e
e.next = f
f.next = g
g.next = None

head = removeDuplicates(a)

while head != None:
    print(head.val, end=" ")
    head = head.next