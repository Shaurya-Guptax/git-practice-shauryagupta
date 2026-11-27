"""Save a student's name and marks, then display the saved text."""

name = input("Student name: ")
marks = input("Marks: ")
file_name = "student_marks.txt"
with open(file_name, "w", encoding="utf-8") as file:
    file.write(name + ", " + marks + "\n")
with open(file_name, "r", encoding="utf-8") as file:
    print("Saved record:", file.read().strip())
