rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
matrix = [[float(x) for x in input("Row " + str(i + 1) + ": ").split()] for i in range(rows)]
print("Matrix total:", sum(sum(row) for row in matrix))
