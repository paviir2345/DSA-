class Node:
    pass

def deleteNode(node):
    node.val = node.next.val
    node.next = node.next.next



a = Node()
b = Node()
c = Node()
d = Node()

a.val = 4
b.val = 5
c.val = 1
d.val = 9

a.next = b
b.next = c
c.next = d
d.next = None


deleteNode(b)

current = a

while current != None:
    print(current.val, end=" ")
    current = current.next