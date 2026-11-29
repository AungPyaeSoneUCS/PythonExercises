books = []
while True:
    title = input("Enter book title (or 'done'): ")
    if title.lower() == "done":
        break
    books.append(title)
print("Catalog:")
for number, title in enumerate(books, 1):
    print(number, title)
