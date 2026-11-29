def simple_interest(principal, rate, years):
    return principal * rate * years / 100

p = float(input("Enter principal: "))
r = float(input("Enter rate percent: "))
t = float(input("Enter years: "))
print("Interest:", simple_interest(p, r, t))
