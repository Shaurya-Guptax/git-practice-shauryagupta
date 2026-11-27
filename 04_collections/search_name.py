"""Look for a name in a small list."""

names = ["Asha", "Ravi", "Meera", "Kabir", "Sara"]
target = input("Name to find: ").strip().lower()
found = False
for name in names:
    if name.lower() == target:
        found = True

if found:
    print("Name found.")
else:
    print("Name not found.")
