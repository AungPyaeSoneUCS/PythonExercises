amount = float(input("Enter amount in USD: "))
rates = {"EUR": 0.92, "GBP": 0.79, "MMK": 2100}
for currency, rate in rates.items():
    print(currency, round(amount * rate, 2))
