with open("notes_output.txt", "w", encoding="utf-8") as f:
    f.write("Python turtle banking project\n")
word = input("Enter word to search: ")
with open("notes_output.txt", "r", encoding="utf-8") as f:
    print("Found:" if word in f.read() else "Not found")
