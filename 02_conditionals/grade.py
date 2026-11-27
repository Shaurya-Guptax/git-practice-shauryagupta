"""Print a grade using the ranges chosen for this exercise."""

marks = float(input("Marks out of 100: "))
if marks < 0 or marks > 100:
    print("Marks must be between 0 and 100.")
elif marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Grade: F")
