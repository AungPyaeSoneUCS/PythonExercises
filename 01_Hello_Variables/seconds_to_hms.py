seconds = int(input("Enter seconds: "))
h, remainder = divmod(seconds, 3600)
m, s = divmod(remainder, 60)
print(f"{h}h {m}m {s}s")
