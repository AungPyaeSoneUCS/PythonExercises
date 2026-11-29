a = [[int(x) for x in input("Row " + str(i + 1) + " of A: ").split()] for i in range(2)]
b = [[int(x) for x in input("Row " + str(i + 1) + " of B: ").split()] for i in range(2)]
for i in range(2):
    print([a[i][j] + b[i][j] for j in range(2)])
