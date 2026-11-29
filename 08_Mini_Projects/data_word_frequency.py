words = input("Enter a sentence: ").lower().split()
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
print("Word frequency:", counts)
