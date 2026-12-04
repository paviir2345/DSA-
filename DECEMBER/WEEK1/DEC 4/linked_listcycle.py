class Node:
    pass

def hasCycle(head):
    slow = head
    fast = head

    while fast != None and fast.next != None:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False



a = Node()
b = Node()
c = Node()
d = Node()

a.val = 3
b.val = 2
c.val = 0
d.val = -4

a.next = b
b.next = c
c.next = d
d.next = b

print(hasCycle(a))
