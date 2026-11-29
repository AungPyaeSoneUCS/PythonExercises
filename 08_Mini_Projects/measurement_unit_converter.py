value = float(input("Enter value: "))
unit = input("Convert from (km/mi/kg/lb): ").lower()
rates = {"km": ("mi", 0.621371), "mi": ("km", 1.609344), "kg": ("lb", 2.20462), "lb": ("kg", 0.453592)}
if unit in rates:
    target, rate = rates[unit]
    print(value * rate, target)
else:
    print("Unknown unit")
