mark = int(input("Enter mark (0-100): "))
if mark >= 80:
    grade = "A"
elif mark >= 60:
    grade = "B"
elif mark >= 40:
    grade = "C"
else:
    grade = "F"
print("Grade:", grade)
