"""Count the occurrences of each character in a string."""

text = input("Enter a string: ")
counts = {}
for character in text:
    if character in counts:
        counts[character] = counts[character] + 1
    else:
        counts[character] = 1
print(counts)
