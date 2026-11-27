"""Read a text file while handling a missing or empty file."""

file_name = input("File name to read (for example notes.txt): ")
try:
    with open(file_name, "r", encoding="utf-8") as file:
        contents = file.read()
    if contents.strip():
        print(contents)
    else:
        print("The file is empty.")
except FileNotFoundError:
    print("That file does not exist yet.")
