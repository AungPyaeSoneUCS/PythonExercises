"""Basic 43 - Sort Words Alphabetically

Deduplicate a word list and sort it case-insensitively.

Run:
    python sort_words.py
"""
import re

TEXT = ("Banana apple Cherry date elderberry Fig grape apple banana "
        "kiwi lemon mango")


def sorted_words(text):
    words = set(re.findall(r"[A-Za-z]+", text))
    return sorted(words, key=str.casefold)


def main(text=None):
    words = sorted_words(text or TEXT)
    print("Sorted vocabulary:")
    for start in range(0, len(words), 6):
        print(", ".join(words[start:start + 6]))
    print("Count:", len(words))
    return words


if __name__ == "__main__":
    main()
