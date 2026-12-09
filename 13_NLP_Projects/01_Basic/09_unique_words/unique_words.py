"""Basic 09 - Unique Words

List every distinct word in alphabetical order.

Run:
    python unique_words.py
"""
import re

TEXT = ("A good vocabulary grows when you read widely. Reading widely also "
        "improves writing, and better writing makes ideas easier to share.")


def unique_words(text):
    return sorted(set(re.findall(r"[a-z']+", text.lower())))


def main(text=None):
    words = unique_words(text or TEXT)
    print("Unique words:", len(words))
    for start in range(0, len(words), 8):
        print(", ".join(words[start:start + 8]))
    return words


if __name__ == "__main__":
    main()
