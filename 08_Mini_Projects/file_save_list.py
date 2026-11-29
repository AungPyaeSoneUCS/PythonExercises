items = input("Enter items separated by spaces: ").split()
with open("saved_list.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(items))
print("List saved")
