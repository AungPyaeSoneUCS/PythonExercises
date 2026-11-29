hours = float(input("Enter hours worked: "))
rate = float(input("Enter hourly rate: "))
overtime = max(0, hours - 40)
pay = (hours - overtime) * rate + overtime * rate * 1.5
print("Gross pay:", round(pay, 2))
