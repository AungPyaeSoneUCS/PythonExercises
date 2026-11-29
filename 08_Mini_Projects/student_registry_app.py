students = []
while True:
    name = input("Enter student name (or 'done'): ")
    if name.lower() == "done":
        break
    students.append({"name": name, "age": int(input("Enter age: "))})
for student in students:
    print(student["name"], "age", student["age"])
