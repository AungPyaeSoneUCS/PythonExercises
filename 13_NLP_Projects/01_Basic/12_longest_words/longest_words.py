"""Basic 12 - Longest Words

Find the longest distinct words in a document.

Run:
    python longest_words.py
"""
import re

TEXT = ("Understanding tokenization, lemmatization and regularization helps "
        "when you evaluate natural language processing systems.")


def longest_words(text, n=6):
    words = set(re.findall(r"[A-Za-z]+", text))
    return sorted(words, key=lambda word: (-len(word), word.lower()))[:n]


def main(text=None):
    for word in longest_words(text or TEXT):
        print(f"{len(word):2d}  {word}")
    return longest_words(text or TEXT)


if __name__ == "__main__":
    main()
