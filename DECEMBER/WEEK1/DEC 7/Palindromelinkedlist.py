class Node:
    pass

def reverse(head):
    previous = None
    current = head

    while current != None:
        nextNode = current.next
        current.next = previous
        previous = current
        current = nextNode

    return previous


def isPalindrome(head):
    slow = head
    fast = head

    while fast != None and fast.next != None:
        slow = slow.next
        fast = fast.next.next

    second = reverse(slow)
    first = head

    while second != None:
        if first.val != second.val:
            return False

        first = first.next
        second = second.next

    return True


# Input: [1,2,2,1]

a = Node()
b = Node()
c = Node()
d = Node()

a.val = 1
b.val = 2
c.val = 2
d.val = 1

a.next = b
b.next = c
c.next = d
d.next = None

print(isPalindrome(a))