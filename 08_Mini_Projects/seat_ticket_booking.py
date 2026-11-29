seats = ["A1", "A2", "A3", "B1", "B2", "B3"]
booked = []
while True:
    seat = input("Enter seat (or 'done'): ").upper()
    if seat == "DONE":
        break
    if seat in seats and seat not in booked:
        booked.append(seat)
        print("Booked", seat)
    else:
        print("Seat unavailable")
print("Booked seats:", booked)
