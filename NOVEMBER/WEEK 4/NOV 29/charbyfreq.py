
def frequencySort(s):
    characters = []
    frequencies = []

    for i in range(len(s)):

        if s[i] not in characters:

            count = 0

            for j in range(len(s)):
                if s[i] == s[j]:
                    count = count + 1

            characters.append(s[i])
            frequencies.append(count)

    result = ""

    while len(characters) > 0:

        maximum = 0
        position = 0

        for i in range(len(frequencies)):
            if frequencies[i] > maximum:
                maximum = frequencies[i]
                position = i

        for j in range(maximum):
            result = result + characters[position]

        characters.pop(position)
        frequencies.pop(position)

    return result


s = "tree"
print(frequencySort(s))
