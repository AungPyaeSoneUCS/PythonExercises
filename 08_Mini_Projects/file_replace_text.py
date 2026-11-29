text = input("Enter text: ")
old = input("Enter word to replace: ")
new = input("Enter new word: ")
with open("replace_output.txt", "w", encoding="utf-8") as f:
    f.write(text.replace(old, new))
print("Replacement saved")
