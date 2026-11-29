def triangle_area(base, height):
    return base * height / 2

base = float(input("Enter base: "))
height = float(input("Enter height: "))
print("Area:", triangle_area(base, height))
