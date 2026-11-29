#list   comma-separated values (items) between square brackets
squares = [1, 4, 9, 16, 25]
print(squares)
print(squares[0]) # 1 
print(squares[-1]) # 25
squares= squares + [36, 49, 64]
print(squares) # [1, 4, 9, 16, 25, 36, 49, 64 ]
squares.append(82) # add the value
squares.append(100) # add the value
print(squares) # [1, 4, 9, 16, 25, 36, 49, 64, 82, 100]
squares[8]=81 # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
print(squares)
squares[2:6]=[3,4,5,6] # replace some values
print(squares)  # [1, 4, 3, 4, 5,6 , 49, 64, 81, 100]
squares[2:6]=[]  # remove some values
print(squares) # [1, 4, 64, 81, 100]
squares[:]=[]  # clear the list by replacing all the elements with an empty list
print(squares)

# nest lists
alpha = ['a', 'b', 'c']
number = [1, 2, 3]
nestList=[alpha,number]
print(nestList)
print(nestList[0])
print(nestList[0][2])
print(nestList[1][0])