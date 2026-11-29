students = {}
while True:
    name = input("Enter student name (or 'done'): ")
    if name.lower() == "done":
        break
    mark = float(input("Enter mark: "))
    students[name] = mark
for name, mark in students.items():
    print(name, mark, "Pass" if mark >= 40 else "Fail")
