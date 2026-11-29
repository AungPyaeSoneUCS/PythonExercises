weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in metres: "))
bmi = weight / height ** 2
print("BMI:", round(bmi, 1), "Category:", "normal" if 18.5 <= bmi < 25 else "check")
