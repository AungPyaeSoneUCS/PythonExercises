"""Basic 44 - Sort Words by Length

Order distinct words from shortest to longest.

Run:
    python sort_words_by_length.py
"""
import re

TEXT = ("A language model learns patterns from data and produces predictions "
        "that improve with more examples and better evaluation.")


def by_length(text):
    words = set(re.findall(r"[A-Za-z]+", text))
    return sorted(words, key=lambda word: (len(word), word.lower()))


def main(text=None):
    words = by_length(text or TEXT)
    for word in words[:20]:
        print(f"{len(word):2d}  {word}")
    print("Shown:", min(20, len(words)), "of", len(words))
    return words


if __name__ == "__main__":
    main()
