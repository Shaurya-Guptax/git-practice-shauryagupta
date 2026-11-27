"""Add all whole numbers from 1 to N."""

limit = int(input("Enter a positive whole number: "))
total = 0
for number in range(1, limit + 1):
    total += number
print("Sum:", total)
