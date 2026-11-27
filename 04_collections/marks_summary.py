"""Read five marks and display a short summary."""

marks = []
for position in range(1, 6):
    mark = float(input("Mark " + str(position) + ": "))
    marks.append(mark)

total = 0
for mark in marks:
    total = total + mark

highest = marks[0]
lowest = marks[0]
for mark in marks:
    if mark > highest:
        highest = mark
    if mark < lowest:
        lowest = mark

print("Total:", total)
print("Average:", total / len(marks))
print("Highest:", highest)
print("Lowest:", lowest)
