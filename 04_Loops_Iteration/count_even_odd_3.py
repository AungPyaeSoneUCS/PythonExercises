evencount=0
oddcount =0
for number in range (1,11):
    print (number)
    if(number%2==0):
        print(number,"is even")
        evencount+=1
    else:
        print(number,"is odd")
        oddcount+=1
print("number of even",evencount)
print("number of odd",oddcount)