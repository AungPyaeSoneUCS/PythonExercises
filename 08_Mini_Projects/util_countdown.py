import time
seconds = int(input("Enter seconds: "))
for remaining in range(seconds, 0, -1):
    print(remaining)
    time.sleep(1)
print("Time up!")
