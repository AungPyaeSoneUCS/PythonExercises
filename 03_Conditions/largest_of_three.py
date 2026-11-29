num_1=int(input("Enter first number"))
num_2=int(input("Enter second number"))
num_3=int(input("Enter third number"))

if num_1 > num_2 and num_1> num_3:
    print("num1 is the largest number",num_1)
elif num_2 > num_1 and num_2> num_3:
    print("num2 is the largest number",num_2)
else:
    print("num3 is the largest number", num_3)
