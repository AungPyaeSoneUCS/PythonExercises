try:
    with open("saved_list.txt", "r", encoding="utf-8") as f:
        print("Items:", f.read().split())
except FileNotFoundError:
    print("Run file_save_list.py first")
