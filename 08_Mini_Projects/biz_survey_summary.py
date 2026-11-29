yes = float(input("Enter yes votes: "))
no = float(input("Enter no votes: "))
print("Yes percentage:", yes / (yes + no) * 100 if yes + no else 0)
