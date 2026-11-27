"""A calculator with a function for each operation."""

def add(first, second):
    return first + second


def subtract(first, second):
    return first - second


def multiply(first, second):
    return first * second


def divide(first, second):
    if second == 0:
        return None
    return first / second


first = float(input("First number: "))
operator = input("Operation (+, -, *, /): ")
second = float(input("Second number: "))
if operator == "+":
    answer = add(first, second)
elif operator == "-":
    answer = subtract(first, second)
elif operator == "*":
    answer = multiply(first, second)
elif operator == "/":
    answer = divide(first, second)
else:
    answer = "unknown"

if answer == "unknown":
    print("Unknown operation.")
else:
    if answer is None:
        print("Cannot divide by zero.")
    else:
        print("Answer:", answer)
