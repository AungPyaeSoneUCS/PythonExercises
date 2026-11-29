rows = []
for i in range(2):
    rows.append(input("Enter name,age: "))
with open("people.csv", "w", encoding="utf-8") as f:
    f.write("name,age\n")
    f.write("\n".join(rows))
print("CSV saved")
