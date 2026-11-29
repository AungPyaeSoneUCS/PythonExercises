text = input("Enter a string: ")
index = int(input("Enter an index: "))
if -len(text) <= index < len(text):
    print("Character:", text[index])
else:
    print("Index out of range")
