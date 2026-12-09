"""Basic 13 - Shortest Content Words

List short words while skipping one- and two-letter noise.

Run:
    python shortest_words.py
"""
import re

TEXT = ("We can use a small set of tools to build big ideas. Each tool is "
        "simple, but the combination is powerful and fun to explore.")


def short_words(text, low=3, high=5):
    words = set(re.findall(r"[a-z]+", text.lower()))
    return sorted((word for word in words if low <= len(word) <= high),
                  key=lambda word: (len(word), word))


def main(text=None):
    words = short_words(text or TEXT)
    print("Short content words:")
    print(", ".join(words))
    print("Count:", len(words))
    return words


if __name__ == "__main__":
    main()
