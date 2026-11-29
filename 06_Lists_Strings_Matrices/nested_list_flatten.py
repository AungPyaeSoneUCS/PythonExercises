groups = []
for i in range(2):
    groups.append(input("Enter values for group " + str(i + 1) + ": ").split())
flat = [item for group in groups for item in group]
print("Flattened:", flat)
