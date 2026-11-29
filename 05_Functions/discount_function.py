def final_price(price, percent):
    return price - price * percent / 100

price = float(input("Enter price: "))
percent = float(input("Enter discount percent: "))
print("Final price:", final_price(price, percent))
