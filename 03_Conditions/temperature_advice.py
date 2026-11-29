temp = float(input("Enter temperature in Celsius: "))
if temp >= 30:
    print("Hot - drink water")
elif temp >= 20:
    print("Warm - comfortable")
elif temp >= 10:
    print("Cool - wear a jacket")
else:
    print("Cold - wear a coat")
