f = open("sktest.txt", "a")
f.write("Good Morning!")
f.close()

#open and read the file after the appending:
f = open("sktest.txt", "r")
print(f.read())