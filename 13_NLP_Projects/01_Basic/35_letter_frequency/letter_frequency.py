"""Basic 35 - Letter Frequency Ranking

Rank letters by frequency and show their share of the text.

Run:
    python letter_frequency.py
"""
from collections import Counter

TEXT = ("The quick brown fox jumps over the lazy dog. Pack my box with five "
        "dozen liquor jugs. How vexingly quick daft zebras jump!")


def rank_letters(text):
    letters = [char.lower() for char in text if char.isalpha()]
    return Counter(letters)


def main(text=None):
    counts = rank_letters(text or TEXT)
    total = sum(counts.values())
    for rank, (letter, count) in enumerate(counts.most_common(), 1):
        print(f"{rank:2d}. {letter} {count:3d} {100 * count / total:5.1f}%")
    return counts


if __name__ == "__main__":
    main()
