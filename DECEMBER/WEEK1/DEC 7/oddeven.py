class Node:
    pass

def oddEvenList(head):
    if head == None:
        return head

    odd = head
    even = head.next
    evenHead = even

    while even != None and even.next != None:
        odd.next = even.next
        odd = odd.next

        even.next = odd.next
        even = even.next

    odd.next = evenHead

    return head


# Input: [1,2,3,4,5]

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

a.next = b
b.next = c
c.next = d
d.next = e
e.next = None

head = oddEvenList(a)

while head != None:
    print(head.val, end=" ")
    head = head.next