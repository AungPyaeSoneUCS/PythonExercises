rows = int(input("Enter number of rows: "))
matrix = [[float(x) for x in input("Row " + str(i + 1) + ": ").split()] for i in range(rows)]
print("Transpose:")
for row in zip(*matrix):
    print(list(row))
