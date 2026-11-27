"""Print a multiplication table from 1 to 10."""

number = int(input("Which number's table? "))
for multiplier in range(1, 11):
    print(number, "x", multiplier, "=", number * multiplier)
