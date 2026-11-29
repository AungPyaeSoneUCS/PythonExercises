lines = []
for i in range(3):
    lines.append(input("Enter line " + str(i + 1) + ": "))
with open("file_lines_output.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("Saved", len(lines), "lines")
