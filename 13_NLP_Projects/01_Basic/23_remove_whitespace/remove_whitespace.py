"""Basic 23 - Remove All Whitespace

Delete spaces, tabs and newlines from a string.

Run:
    python remove_whitespace.py
"""
import re

TEXT = "  NLP\tprojects\nare fun to build  "


def strip_all_whitespace(text):
    return re.sub(r"\s+", "", text)


def main(text=None):
    text = text or TEXT
    compact = strip_all_whitespace(text)
    print("Input   :", repr(text))
    print("Compact :", repr(compact))
    print("Removed :", len(text) - len(compact), "whitespace characters")
    return compact


if __name__ == "__main__":
    main()
