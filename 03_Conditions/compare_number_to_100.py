#In the high level programming language that your school has choosen to use, write and run a short program to test if a number input is greater than or ewual to 100 or less than 100.
num=int(input("Enter Number"))
if num>100 or num==100:
    print(num,"is greater than or equal to 100")
else:
    print(num,"less than 100")