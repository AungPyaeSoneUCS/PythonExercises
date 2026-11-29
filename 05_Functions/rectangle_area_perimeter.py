# Function rectangle
def rectangle(length, width):
    area = length * width
    circumference = (2 * length) + (2 * width)
    return area, circumference
#Main program
rectangleLength = int(input("Please enter the length of the rectangle"))
rectangleWidth = int(input("Please enter the width of the rectangle"))
rectangleArea, rectangleCircumference  = rectangle 
(rectangleLength, rectangleWidth)
print(rectangleArea)
print(rectangleCircumference)