text = input("Enter text to copy: ")
with open("copy_source.txt", "w", encoding="utf-8") as f:
    f.write(text)
with open("copy_source.txt", "r", encoding="utf-8") as f:
    with open("copy_destination.txt", "w", encoding="utf-8") as out:
        out.write(f.read())
print("Copied")
