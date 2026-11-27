"""Count vowels in a word or short phrase."""

word = input("Enter a word: ").lower()
vowel_count = 0
for letter in word:
    if letter in "aeiou":
        vowel_count += 1
print("Vowels:", vowel_count)
