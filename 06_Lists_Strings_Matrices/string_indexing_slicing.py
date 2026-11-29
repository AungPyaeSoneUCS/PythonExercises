word='Python'

print(word[0]) # P character in position 0
print(word[5]) # n character in position 5
print(word[-1])  # n last character
print(word[-2])  # o second-last character
print(word[0:2]) # Py  
print(word[2:5]) # tho 
print(word[:2])  # Py  character from the beginning to position 2
print(word[4:])  # on  characters from position 4 (included) to the end
print(word[-2:]) # on  characters from the second-last (included) to the end
print(word[:2] + word[3:]) # Pyhon
print(word[:4] + word[4:]) # Python
print(word[4:42])  # on
print(word[42:])   # not defind

#word[0] = 'J'  # Python strings cannot be changed
#print(word)
print('J' + word[1:])   # Jython

s = 'supercalifragilisticexpialidocious'
print(len(s))

