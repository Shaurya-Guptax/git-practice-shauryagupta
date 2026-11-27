"""Simple comparison and logical operator examples."""

first = int(input("First whole number: "))
second = int(input("Second whole number: "))
print("First is greater:", first > second)
print("Numbers are equal:", first == second)
print("First is smaller or equal:", first <= second)
print("Both positive:", first > 0 and second > 0)
print("At least one is even:", first % 2 == 0 or second % 2 == 0)
