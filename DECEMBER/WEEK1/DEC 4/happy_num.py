def nextNumber(n):
    total = 0

    while n > 0:
        digit = n % 10
        total = total + digit * digit
        n = n // 10

    return total


def isHappy(n):
    slow = n
    fast = n

    while True:
        slow = nextNumber(slow)
        fast = nextNumber(nextNumber(fast))

        if slow == fast:
            break

    return slow == 1



n = 19

print(isHappy(n))