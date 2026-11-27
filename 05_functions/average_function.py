"""Calculate the average of a list of marks."""

def average(marks):
    if len(marks) == 0:
        return 0
    total = 0
    for mark in marks:
        total = total + mark
    return total / len(marks)


marks = []
for position in range(1, 6):
    mark = float(input("Mark " + str(position) + ": "))
    marks.append(mark)
print("Average:", average(marks))
