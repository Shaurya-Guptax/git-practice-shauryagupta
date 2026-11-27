"""Read two numbers and show the four basic arithmetic results."""

first = float(input("First number: "))
second = float(input("Second number: "))
print("Sum:", first + second)
print("Difference:", first - second)
print("Product:", first * second)
if second == 0:
    print("Quotient: cannot divide by zero")
else:
    print("Quotient:", first / second)
