squares=[1,4,9,16,25]
print(squares)
print(squares[0])
print(squares[-5])
squares=squares + [36,49,64]
print(squares)
print(squares[7])
squares.append(82)
squares.append(100)
print(squares)
squares[5]=81
print(squares)
squares[2:6]=[3,4,5,6]
print(squares)
squares[2:6]=[]
print(squares)
squares[:]=[]
print(squares)