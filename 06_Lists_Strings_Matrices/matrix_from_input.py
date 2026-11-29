rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
matrix = [[input(f"Row {r + 1}, column {c + 1}: ") for c in range(cols)] for r in range(rows)]
for row in matrix:
    print(row)
