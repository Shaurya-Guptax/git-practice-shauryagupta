"""Handle input that cannot be converted to a number."""

try:
    number = float(input("Enter a number: "))
    print("You entered:", number)
except ValueError:
    print("That was not a valid number.")
