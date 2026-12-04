class Node:
    pass

def detectCycle(head):
    slow = head
    fast = head

    while fast != None and fast.next != None:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            slow = head

            while slow != fast:
                slow = slow.next
                fast = fast.next

            return slow

    return None


# Input: head = [3,2,0,-4], pos = 1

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

answer = detectCycle(a)

if answer != None:
    print(answer.val)
else:
    print("No cycle")
