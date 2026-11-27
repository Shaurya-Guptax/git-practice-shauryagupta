"""A small calculator using if/elif."""

first = float(input("First number: "))
operator = input("Operation (+, -, *, /): ")
second = float(input("Second number: "))
if operator == "+":
    print("Answer:", first + second)
elif operator == "-":
    print("Answer:", first - second)
elif operator == "*":
    print("Answer:", first * second)
elif operator == "/":
    if second == 0:
        print("Cannot divide by zero.")
    else:
        print("Answer:", first / second)
else:
    print("Unknown operation.")
