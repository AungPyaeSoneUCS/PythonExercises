evencount=0
oddcount=0

for number in range(1,11):

   if (number%2==0):
        print(number,"is even number")
        evencount=evencount+1
    else:
        print(number,"is odd number")
        oddcount=oddcount+1
print("The number of even count is",evencount)
print("The number of odd count is",oddcount)
