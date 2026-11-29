
def lengthOfLongestSubstring(s):
    maximum = 0

    for i in range(len(s)):
        for j in range(i, len(s)):

            duplicate = False

            for k in range(i, j):
                if s[k] == s[j]:
                    duplicate = True
                    break

            if duplicate:
                break

            length = j - i + 1

            if length > maximum:
                maximum = length

    return maximum


s = "abcabcbb"
print(lengthOfLongestSubstring(s))
