text= input("Enter your text")
count=0
for character in text:
    if (character in "aAeEiIoOuU"):
        count=count+1
print("The  number of vowels",count)