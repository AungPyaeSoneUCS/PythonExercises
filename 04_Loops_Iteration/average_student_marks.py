for student in range(1, 21):
    sum = 0
    for mark in range(1, 6):
        nextMark = int(input("Please enter a mark"))
        sum = sum + nextMark
    averageMark = sum/5
    print(averageMark)
