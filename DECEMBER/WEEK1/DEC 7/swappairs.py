class Node:
    pass

def swapPairs(head):
    dummy = Node()
    dummy.next = head

    previous = dummy

    while previous.next != None and previous.next.next != None:

        first = previous.next
        second = first.next

        first.next = second.next
        second.next = first
        previous.next = second

        previous = first

    return dummy.next


# Input: [1,2,3,4]

a = Node()
b = Node()
c = Node()
d = Node()

a.val = 1
b.val = 2
c.val = 3
d.val = 4

a.next = b
b.next = c
c.next = d
d.next = None

head = swapPairs(a)

while head != None:
    print(head.val, end=" ")
    head = head.next