"""Basic 42 - Remove Duplicate Words

Keep the first occurrence of each word and drop repeats.

Run:
    python remove_duplicate_words.py
"""
import re

TEXT = ("the quick brown fox jumps over the lazy dog the fox jumps again "
        "over the dog and the fox keeps jumping")


def remove_duplicates(text):
    seen = set()
    result = []
    for word in re.findall(r"[A-Za-z']+", text):
        key = word.lower()
        if key not in seen:
            seen.add(key)
            result.append(word)
    return " ".join(result)


def main(text=None):
    text = text or TEXT
    cleaned = remove_duplicates(text)
    print("Before:", text)
    print("After :", cleaned)
    print("Words removed:", len(text.split()) - len(cleaned.split()))
    return cleaned


if __name__ == "__main__":
    main()
