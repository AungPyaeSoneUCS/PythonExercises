try:
    with open("file_lines_output.txt", "r", encoding="utf-8") as f:
        print("Words:", len(f.read().split()))
except FileNotFoundError:
    print("Run file_write_lines.py first")
