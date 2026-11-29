import random
choice = input("Choose odd or even: ").lower()
number = random.randint(1, 100)
result = "even" if number % 2 == 0 else "odd"
print("Number:", number)
print("You win!" if choice == result else "You lose")
