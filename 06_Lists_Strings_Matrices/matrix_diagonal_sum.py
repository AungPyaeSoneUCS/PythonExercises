size = int(input("Enter matrix size: "))
matrix = [[int(x) for x in input("Enter a row: ").split()] for _ in range(size)]
print("Diagonal sum:", sum(matrix[i][i] for i in range(size)))
