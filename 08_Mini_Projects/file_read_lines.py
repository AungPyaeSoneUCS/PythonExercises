try:
    with open("file_lines_output.txt", "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("Run file_write_lines.py first")
