"""Write a short message to a file and read it back."""

file_name = "practice_note.txt"
with open(file_name, "w", encoding="utf-8") as file:
    file.write("I am practising Python file handling.\n")
with open(file_name, "r", encoding="utf-8") as file:
    print(file.read())
