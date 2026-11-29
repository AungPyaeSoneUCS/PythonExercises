# Function rectangle
def rectangle(length, width):
    area = length * width
    return area
#Main program
rectangleLength = int(input("Please enter the length of the rectangle"))

rectangleWidth = int(input("Please enter the width of the rectangle"))

rectangleArea  = rectangle(rectangleLength, rectangleWidth)
print(rectangleArea)