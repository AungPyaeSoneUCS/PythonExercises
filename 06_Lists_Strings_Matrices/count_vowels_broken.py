sentence=input("Enter your sentence")
string=sentence.lower()
print(string)
count=0
list['a','e','i','o','u']
for i in string:
    if i in list:
        count += 1
print("The number of vowels",count)