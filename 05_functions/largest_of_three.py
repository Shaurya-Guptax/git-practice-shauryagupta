"""Return the largest of three numbers."""

def largest(first, second, third):
    biggest = first
    if second > biggest:
        biggest = second
    if third > biggest:
        biggest = third
    return biggest


first = float(input("First number: "))
second = float(input("Second number: "))
third = float(input("Third number: "))
print("Largest:", largest(first, second, third))
