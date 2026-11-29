import time
minutes = int(input("Enter focus minutes: "))
print("Focus session started")
for remaining in range(minutes * 60, 0, -1):
    if remaining % 60 == 0:
        print("Minutes left:", remaining // 60)
    time.sleep(1)
print("Time is up! Take a break.")
