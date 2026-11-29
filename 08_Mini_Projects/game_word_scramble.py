word = "turtle"
scrambled = word[2:] + word[:2]
print("Scrambled:", scrambled)
print("Correct!" if input("Your guess: ").lower() == word else "Wrong")
