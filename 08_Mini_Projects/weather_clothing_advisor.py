temp = float(input("Enter temperature: "))
condition = input("Enter condition (sunny/rainy/windy): ").lower()
advice = []
if temp > 30:
    advice.append("Stay hydrated")
elif temp < 10:
    advice.append("Wear a coat")
if condition == "rainy":
    advice.append("Take an umbrella")
elif condition == "sunny":
    advice.append("Wear sunscreen")
elif condition == "windy":
    advice.append("Hold your hat")
print(" | ".join(advice) if advice else "Nice weather!")
