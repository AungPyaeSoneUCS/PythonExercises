rooms = 1
attendees=int(input("Enter attendees"))
if attendees >= 100:
    rooms += 3
if attendees <= 200:
    rooms += 7
elif attendees <= 400:
    rooms += 14
print(rooms)