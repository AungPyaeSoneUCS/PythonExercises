
sentence= input("Enter the sentence")
count =0
for character in sentence:
    if(character in "aeiouAEIOU" ):
        count =count+1
print("The number of vowles are",count)