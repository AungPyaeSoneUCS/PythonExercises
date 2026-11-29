evencount =0
oddcount=0

for number in range(1,11):

    if(number%2==0):
        print(number,"is even")
        evencount =evencount+1
    else:
        print(number,"is odd")
        oddcount=oddcount+1
print("The number of evencount is",evencount)
print("The number of oddcount is",oddcount)