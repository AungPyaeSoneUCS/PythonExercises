matrix = [[int(x) for x in input("Enter a row of numbers: ").split()] for _ in range(2)]
for row in zip(*matrix):
    print(list(row))
