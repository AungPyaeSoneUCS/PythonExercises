note = input("Enter a note: ")
with open("notes_output.txt", "a", encoding="utf-8") as f:
    f.write(note + "\n")
print("Note appended")
