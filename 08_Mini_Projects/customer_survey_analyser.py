ratings = []
for question in range(3):
    ratings.append(int(input("Rate question " + str(question + 1) + " from 1 to 5: ")))
print("Average rating:", sum(ratings) / len(ratings))
print("Recommend:", "yes" if sum(ratings) / len(ratings) >= 4 else "no")
