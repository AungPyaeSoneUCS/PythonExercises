import json
name = input("Enter name: ")
age = int(input("Enter age: "))
print(json.dumps({"name": name, "age": age}, indent=2))
