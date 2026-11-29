count=0
total_weight=0
weight=int(input("Enter the weight of sack of rice"))
while weight !=-1:
    count=count+1
    total_weight =total_weight+weight
    weight = int(input("Enter the weight of sack of rice"))

print("The total number of weight",total_weight)
print("The total number of user keyin",count)
