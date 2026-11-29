num_1 =15
num_2= 5

operator =input("Enter the operator")
if operator=="+":
    answer=num_1+num_2
    print("Answer is",answer)
elif operator=="-":
    answer=num_1-num_2
    print("Answer is",answer)
elif operator=="*":
    answer=num_1*num_2
    print("Answer is",answer)
elif operator=="/":
    answer=num_1/num_2
    print("Answer is",answer)
else: print("Invalid operator")