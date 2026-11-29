def grade(mark):
    if mark >= 80:
        return "A"
    if mark >= 60:
        return "B"
    if mark >= 40:
        return "C"
    return "F"

print("Grade:", grade(int(input("Enter mark: "))))
