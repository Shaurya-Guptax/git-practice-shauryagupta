"""A simple menu program for saving and finding student records."""

DATA_FILE = "students.txt"


def load_students():
    """Read saved students from the text file."""
    students = []
    try:
        file = open(DATA_FILE, "r")
        for line in file:
            line = line.strip()
            if line != "":
                parts = line.split("|")
                if len(parts) == 3:
                    name = parts[0]
                    roll_number = parts[1]
                    marks_text = parts[2].split(",")
                    marks = []
                    for mark in marks_text:
                        marks.append(float(mark))
                    student = {"name": name, "roll_number": roll_number, "marks": marks}
                    students.append(student)
        file.close()
    except FileNotFoundError:
        # The file is made the first time a student is added.
        pass
    except ValueError:
        print("There is a problem with a mark in the saved file.")
    return students


def save_students(students):
    """Write all student records to the text file."""
    try:
        file = open(DATA_FILE, "w")
        for student in students:
            marks_text = ""
            for mark in student["marks"]:
                marks_text = marks_text + str(mark) + ","
            marks_text = marks_text[:-1]
            line = student["name"] + "|" + student["roll_number"] + "|" + marks_text
            file.write(line + "\n")
        file.close()
    except OSError:
        print("The records could not be saved.")


def get_marks():
    """Ask for marks separated by commas."""
    while True:
        marks_text = input("Enter marks separated by commas: ")
        parts = marks_text.split(",")
        marks = []
        try:
            for part in parts:
                mark = float(part)
                if mark < 0 or mark > 100:
                    print("Marks must be from 0 to 100.")
                    marks = []
                    break
                marks.append(mark)
            if len(marks) > 0:
                return marks
            print("Please enter at least one valid mark.")
        except ValueError:
            print("Please enter numbers separated by commas.")


def add_student(students):
    """Ask for a student's details and save them."""
    name = input("Student name: ").strip()
    roll_number = input("Roll number: ").strip()

    if name == "" or roll_number == "":
        print("Name and roll number cannot be blank.")
        return

    already_exists = False
    for student in students:
        if student["roll_number"].lower() == roll_number.lower():
            already_exists = True

    if already_exists:
        print("That roll number is already saved.")
        return

    marks = get_marks()
    student = {"name": name, "roll_number": roll_number, "marks": marks}
    students.append(student)
    save_students(students)
    print("Student added.")


def view_students(students):
    """Show all the saved student records."""
    if len(students) == 0:
        print("No student records yet.")
    else:
        for student in students:
            print("Name:", student["name"])
            print("Roll number:", student["roll_number"])
            print("Marks:", student["marks"])
            total = 0
            for mark in student["marks"]:
                total = total + mark
            if len(student["marks"]) > 0:
                average = total / len(student["marks"])
                print("Average:", round(average, 2))
            print("--------------------")


def search_student(students):
    """Find a student by roll number."""
    search_roll = input("Enter the roll number to search: ").strip()
    found = False
    for student in students:
        if student["roll_number"].lower() == search_roll.lower():
            print("Name:", student["name"])
            print("Roll number:", student["roll_number"])
            print("Marks:", student["marks"])
            found = True
    if found == False:
        print("Student not found.")


def calculate_average(students):
    """Calculate the average for one student."""
    search_roll = input("Enter the roll number: ").strip()
    found = False
    for student in students:
        if student["roll_number"].lower() == search_roll.lower():
            total = 0
            for mark in student["marks"]:
                total = total + mark
            if len(student["marks"]) > 0:
                average = total / len(student["marks"])
                print(student["name"], "average:", round(average, 2))
            else:
                print("No marks saved for this student.")
            found = True
    if found == False:
        print("Student not found.")


def main():
    """Show the menu until the user chooses to exit."""
    students = load_students()
    choice = ""
    while choice != "5":
        print("\nStudent Management System")
        print("1. Add student")
        print("2. View all students")
        print("3. Search by roll number")
        print("4. Calculate average marks")
        print("5. Exit")
        choice = input("Choose 1 to 5: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            calculate_average(students)
        elif choice == "5":
            print("Goodbye!")
        else:
            print("Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
