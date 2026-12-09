"""Basic 06 - Character Frequency

Count the most common letters in a piece of text.

Run:
    python char_frequency.py
"""
from collections import Counter

TEXT = ("Natural language processing combines linguistics, statistics and "
        "software engineering to make sense of human language.")


def letter_counts(text):
    letters = [char.lower() for char in text if char.isalpha()]
    return Counter(letters)


def main(text=None):
    counts = letter_counts(text or TEXT)
    total = sum(counts.values())
    print("Total letters:", total)
    for letter, count in counts.most_common(10):
        share = 100.0 * count / total
        print(f"{letter}: {count:3d} ({share:4.1f}%)")
    return counts


if __name__ == "__main__":
    main()
