class Node:
    pass

def insert(head, value, position):
    newNode = Node()
    newNode.val = value

    if position == 0:
        newNode.prev = None
        newNode.next = head

        if head != None:
            head.prev = newNode

        return newNode

    current = head
    i = 0

    while i < position - 1:
        current = current.next
        i = i + 1

    newNode.next = current.next
    newNode.prev = current

    if current.next != None:
        current.next.prev = newNode

    current.next = newNode

    return head




a = Node()
b = Node()
c = Node()

a.val = 1
b.val = 2
c.val = 4

a.prev = None
a.next = b

b.prev = a
b.next = c

c.prev = b
c.next = None

head = insert(a, 3, 2)

while head != None:
    print(head.val, end=" ")
    head = head.next