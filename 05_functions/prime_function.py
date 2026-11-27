"""Check whether a number is prime using a function."""

def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, number):
        if number % divisor == 0:
            return False
    return True


number = int(input("Whole number: "))
if is_prime(number):
    print("Prime")
else:
    print("Not prime")
