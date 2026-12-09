"""Basic 40 - Find a Keyword

Check whether a keyword occurs and report its word positions.

Run:
    python contains_keyword.py
"""
import re

TEXT = ("Natural language processing helps computers understand language. "
        "A language model learns patterns, and language data keeps improving.")


def find_keyword(text, keyword):
    words = re.findall(r"[a-z']+", text.lower())
    positions = [index for index, word in enumerate(words) if word == keyword.lower()]
    return positions


def main(text=None):
    keyword = "language"
    positions = find_keyword(text or TEXT, keyword)
    print(f"Keyword: {keyword!r}")
    print("Found:", bool(positions))
    print("Word positions:", positions)
    print("Occurrences:", len(positions))
    return positions


if __name__ == "__main__":
    main()
