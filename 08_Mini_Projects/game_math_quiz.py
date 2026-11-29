import random
a, b = random.randint(1, 10), random.randint(1, 10)
answer = int(input(f"What is {a} + {b}? "))
print("Correct" if answer == a + b else "Wrong")
