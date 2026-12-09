class Node:
    pass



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

head = a

# Print forward
print("Forward:")

current = head

while current != None:
    print(current.val, end=" ")
    if current.next == None:
        tail = current
    current = current.next


print()
print("Backward:")

current = tail

while current != None:
    print(current.val, end=" ")
    current = current.prev