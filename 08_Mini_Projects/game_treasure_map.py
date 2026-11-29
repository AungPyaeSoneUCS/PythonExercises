position = 0
treasure = 4
for step in range(6):
    position += 1 if input("Go right? (y/n): ").lower() == "y" else -1
    if position == treasure:
        print("Treasure found!")
        break
else:
    print("No treasure found")
