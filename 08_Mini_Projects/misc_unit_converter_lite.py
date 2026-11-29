value = float(input("Enter value: "))
unit = input("km/mi/kg/lb: ").lower()
rates = {"km": 0.621371, "mi": 1.609344, "kg": 2.20462, "lb": 0.453592}
print("Result:", value * rates.get(unit, 1))
