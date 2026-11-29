counteven=0
countodd=0
for number in range(1,100):
    if number%2==0:
                   print(number,"is even number")
                   counteven+=1
    else:
              print(number,"is odd number")
              countodd+=1
print("Total number of even is",counteven)
print("Total number of odd is",countodd)